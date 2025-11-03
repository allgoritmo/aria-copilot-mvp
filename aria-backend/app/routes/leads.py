from fastapi import APIRouter
from app.storage import leads_db
from app.models import Lead, LeadMetrics, LeadStats, LeadTier, LeadStatus, LeadOrigin
from datetime import datetime, timedelta
from typing import Optional

router = APIRouter(prefix="/api/leads", tags=["leads"])


@router.get("/", response_model=list[Lead])
async def get_leads(
    tier: Optional[LeadTier] = None,
    status: Optional[LeadStatus] = None,
    origin: Optional[LeadOrigin] = None,
    search: Optional[str] = None
):
    leads = list(leads_db.values())
    
    if tier:
        leads = [l for l in leads if l.tier == tier]
    if status:
        leads = [l for l in leads if l.status == status]
    if origin:
        leads = [l for l in leads if l.origin == origin]
    if search:
        search_lower = search.lower()
        leads = [l for l in leads if 
                 search_lower in l.name.lower() or 
                 search_lower in l.email.lower() or
                 (l.company and search_lower in l.company.lower())]
    
    leads.sort(key=lambda x: x.created_at, reverse=True)
    
    return leads


@router.get("/metrics", response_model=LeadMetrics)
async def get_lead_metrics():
    leads = list(leads_db.values())
    
    total_leads = len(leads)
    qualified_leads = len([l for l in leads if l.status == LeadStatus.QUALIFIED])
    conversions = len([l for l in leads if l.status == LeadStatus.CONVERTED])
    conversations = sum(l.conversation_count for l in leads)
    
    return LeadMetrics(
        total_leads=total_leads,
        qualified_leads=qualified_leads,
        conversions=conversions,
        conversations=conversations,
        leads_change=12.0,
        qualified_change=8.0,
        conversions_change=15.0,
        conversations_change=5.0
    )


@router.get("/stats", response_model=LeadStats)
async def get_lead_stats():
    leads = list(leads_db.values())
    
    total = len(leads)
    tier_counts = {}
    for lead in leads:
        tier_counts[lead.tier.value] = tier_counts.get(lead.tier.value, 0) + 1
    
    tier_distribution = {
        tier: (count / total * 100) if total > 0 else 0
        for tier, count in tier_counts.items()
    }
    
    origin_counts = {}
    for lead in leads:
        origin_counts[lead.origin.value] = origin_counts.get(lead.origin.value, 0) + 1
    
    origin_distribution = {
        origin: (count / total * 100) if total > 0 else 0
        for origin, count in origin_counts.items()
    }
    
    now = datetime.now()
    leads_over_time = []
    for i in range(30, -1, -1):
        date = now - timedelta(days=i)
        date_str = date.strftime("%d/%m")
        
        count = len([l for l in leads if l.created_at.date() <= date.date()])
        
        leads_over_time.append({
            "date": date_str,
            "count": count
        })
    
    return LeadStats(
        tier_distribution=tier_distribution,
        origin_distribution=origin_distribution,
        leads_over_time=leads_over_time
    )


@router.get("/{lead_id}", response_model=Lead)
async def get_lead(lead_id: str):
    return leads_db.get(lead_id)
