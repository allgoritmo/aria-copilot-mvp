import { useState, useEffect } from 'react';
import { api } from '../lib/api';
import { LeadMetrics, LeadStats } from '../types';
import { TrendingUp, Users, CheckCircle, MessageCircle } from 'lucide-react';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { LineChart, Line, PieChart, Pie, Cell, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

const TIER_COLORS = {
  GOLD: '#DAA520',
  SILVER: '#C0C0C0',
  BRONZE: '#CD7F32',
  LOW: '#9CA3AF',
};

const ORIGIN_COLORS = {
  WIDGET: '#CD5C5C',
  TYPEFORM: '#B8860B',
  WHATSAPP: '#25D366',
  MANUAL: '#6B7280',
};

export default function Dashboard() {
  const [metrics, setMetrics] = useState<LeadMetrics | null>(null);
  const [stats, setStats] = useState<LeadStats | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadDashboardData();
  }, []);

  const loadDashboardData = async () => {
    try {
      const [metricsData, statsData] = await Promise.all([
        api.getLeadMetrics(),
        api.getLeadStats(),
      ]);
      setMetrics(metricsData);
      setStats(statsData);
    } catch (error) {
      console.error('Error loading dashboard data:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center h-full">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-terracotta mx-auto"></div>
          <p className="mt-4 text-gray-600">Carregando dashboard...</p>
        </div>
      </div>
    );
  }

  const tierData = stats?.tier_distribution
    ? Object.entries(stats.tier_distribution).map(([name, value]) => ({
        name,
        value: parseFloat(value.toFixed(1)),
      }))
    : [];

  const originData = stats?.origin_distribution
    ? Object.entries(stats.origin_distribution).map(([name, value]) => ({
        name,
        value: parseFloat(value.toFixed(1)),
      }))
    : [];

  return (
    <div className="p-6 bg-gray-50 h-full overflow-auto">
      <div className="max-w-7xl mx-auto space-y-6">
        <div>
          <h1 className="text-3xl font-bold text-gray-900">Dashboard de Leads</h1>
          <p className="text-gray-600 mt-1">Visão geral das suas conversões e métricas</p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
          <Card className="shadow-lg hover:shadow-xl transition-shadow duration-300" style={{ boxShadow: '0 4px 20px rgba(205, 92, 92, 0.15)' }}>
            <CardHeader className="flex flex-row items-center justify-between pb-2">
              <CardTitle className="text-sm font-medium text-gray-600">Total de Leads</CardTitle>
              <TrendingUp className="w-5 h-5 text-terracotta" />
            </CardHeader>
            <CardContent>
              <div className="text-3xl font-bold text-gray-900">{metrics?.total_leads || 0}</div>
              <p className="text-xs text-green-600 mt-1">
                +{metrics?.leads_change || 0}% vs último mês
              </p>
            </CardContent>
          </Card>

          <Card className="shadow-lg hover:shadow-xl transition-shadow duration-300" style={{ boxShadow: '0 4px 20px rgba(184, 134, 11, 0.15)' }}>
            <CardHeader className="flex flex-row items-center justify-between pb-2">
              <CardTitle className="text-sm font-medium text-gray-600">Qualificados</CardTitle>
              <CheckCircle className="w-5 h-5 text-mustard" />
            </CardHeader>
            <CardContent>
              <div className="text-3xl font-bold text-gray-900">{metrics?.qualified_leads || 0}</div>
              <p className="text-xs text-green-600 mt-1">
                +{metrics?.qualified_change || 0}% vs último mês
              </p>
            </CardContent>
          </Card>

          <Card className="shadow-lg hover:shadow-xl transition-shadow duration-300" style={{ boxShadow: '0 4px 20px rgba(218, 165, 32, 0.15)' }}>
            <CardHeader className="flex flex-row items-center justify-between pb-2">
              <CardTitle className="text-sm font-medium text-gray-600">Conversões</CardTitle>
              <Users className="w-5 h-5 text-golden" />
            </CardHeader>
            <CardContent>
              <div className="text-3xl font-bold text-gray-900">{metrics?.conversions || 0}</div>
              <p className="text-xs text-green-600 mt-1">
                +{metrics?.conversions_change || 0}% vs último mês
              </p>
            </CardContent>
          </Card>

          <Card className="shadow-lg hover:shadow-xl transition-shadow duration-300" style={{ boxShadow: '0 4px 20px rgba(205, 92, 92, 0.15)' }}>
            <CardHeader className="flex flex-row items-center justify-between pb-2">
              <CardTitle className="text-sm font-medium text-gray-600">Conversas</CardTitle>
              <MessageCircle className="w-5 h-5 text-terracotta" />
            </CardHeader>
            <CardContent>
              <div className="text-3xl font-bold text-gray-900">{metrics?.conversations || 0}</div>
              <p className="text-xs text-green-600 mt-1">
                +{metrics?.conversations_change || 0}% vs último mês
              </p>
            </CardContent>
          </Card>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          <Card className="shadow-lg" style={{ boxShadow: '0 4px 20px rgba(0, 0, 0, 0.1)' }}>
            <CardHeader>
              <CardTitle>Leads nos Últimos 30 Dias</CardTitle>
            </CardHeader>
            <CardContent>
              <ResponsiveContainer width="100%" height={300}>
                <LineChart data={stats?.leads_over_time || []}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#E5E7EB" />
                  <XAxis dataKey="date" stroke="#6B7280" style={{ fontSize: '12px' }} />
                  <YAxis stroke="#6B7280" style={{ fontSize: '12px' }} />
                  <Tooltip contentStyle={{ backgroundColor: '#FFF', borderRadius: '8px', border: '1px solid #E5E7EB' }} />
                  <Legend />
                  <Line type="monotone" dataKey="count" stroke="#CD5C5C" strokeWidth={3} name="Leads" dot={{ fill: '#CD5C5C', r: 4 }} activeDot={{ r: 6 }} />
                </LineChart>
              </ResponsiveContainer>
            </CardContent>
          </Card>

          <Card className="shadow-lg" style={{ boxShadow: '0 4px 20px rgba(0, 0, 0, 0.1)' }}>
            <CardHeader>
              <CardTitle>Distribuição por Tier</CardTitle>
            </CardHeader>
            <CardContent>
              <ResponsiveContainer width="100%" height={300}>
                <PieChart>
                  <Pie
                    data={tierData}
                    cx="50%"
                    cy="50%"
                    labelLine={false}
                    label={({ name, value }) => `${name}: ${value}%`}
                    outerRadius={100}
                    fill="#8884d8"
                    dataKey="value"
                  >
                    {tierData.map((entry, index) => (
                      <Cell key={`cell-${index}`} fill={TIER_COLORS[entry.name as keyof typeof TIER_COLORS] || '#9CA3AF'} />
                    ))}
                  </Pie>
                  <Tooltip contentStyle={{ backgroundColor: '#FFF', borderRadius: '8px', border: '1px solid #E5E7EB' }} />
                </PieChart>
              </ResponsiveContainer>
            </CardContent>
          </Card>
        </div>

        <Card className="shadow-lg" style={{ boxShadow: '0 4px 20px rgba(0, 0, 0, 0.1)' }}>
          <CardHeader>
            <CardTitle>Distribuição por Origem</CardTitle>
          </CardHeader>
          <CardContent>
            <ResponsiveContainer width="100%" height={300}>
              <PieChart>
                <Pie
                  data={originData}
                  cx="50%"
                  cy="50%"
                  labelLine={false}
                  label={({ name, value }) => `${name}: ${value}%`}
                  outerRadius={100}
                  fill="#8884d8"
                  dataKey="value"
                >
                  {originData.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={ORIGIN_COLORS[entry.name as keyof typeof ORIGIN_COLORS] || '#9CA3AF'} />
                  ))}
                </Pie>
                <Tooltip contentStyle={{ backgroundColor: '#FFF', borderRadius: '8px', border: '1px solid #E5E7EB' }} />
              </PieChart>
            </ResponsiveContainer>
          </CardContent>
        </Card>
      </div>
    </div>
  );
}
