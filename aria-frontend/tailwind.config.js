/** @type {import('tailwindcss').Config} */
export default {
    darkMode: ["class"],
    content: ["./index.html", "./src/**/*.{ts,tsx,js,jsx}"],
  theme: {
  	extend: {
  		borderRadius: {
  			lg: 'var(--radius)',
  			md: 'calc(var(--radius) - 2px)',
  			sm: 'calc(var(--radius) - 4px)'
  		},
  		colors: {
  			sidebar: {
  				DEFAULT: 'hsl(var(--sidebar-background))',
  				foreground: 'hsl(var(--sidebar-foreground))',
  				primary: 'hsl(var(--sidebar-primary))',
  				'primary-foreground': 'hsl(var(--sidebar-primary-foreground))',
  				accent: 'hsl(var(--sidebar-accent))',
  				'accent-foreground': 'hsl(var(--sidebar-accent-foreground))',
  				border: 'hsl(var(--sidebar-border))',
  				ring: 'hsl(var(--sidebar-ring))'
  			},
  			terracotta: {
  				DEFAULT: '#CD5C5C',
  				50: '#F5E5E5',
  				100: '#EBCCCC',
  				200: '#E0A0A0',
  				300: '#D67373',
  				400: '#D16767',
  				500: '#CD5C5C',
  				600: '#B84A4A',
  				700: '#8F3939',
  				800: '#662828',
  				900: '#3D1818',
  			},
  			mustard: {
  				DEFAULT: '#B8860B',
  				50: '#F5EED5',
  				100: '#EDE3B8',
  				200: '#E2D07E',
  				300: '#D7BD44',
  				400: '#CCA61A',
  				500: '#B8860B',
  				600: '#947009',
  				700: '#6F5407',
  				800: '#4A3804',
  				900: '#251C02',
  			},
  			golden: {
  				DEFAULT: '#DAA520',
  				50: '#F9EFD9',
  				100: '#F5E7C4',
  				200: '#EDD79A',
  				300: '#E5C770',
  				400: '#DDB646',
  				500: '#DAA520',
  				600: '#B18619',
  				700: '#836412',
  				800: '#56420C',
  				900: '#282005',
  			},
  		},
  		keyframes: {
  			'accordion-down': {
  				from: {
  					height: '0'
  				},
  				to: {
  					height: 'var(--radix-accordion-content-height)'
  				}
  			},
  			'accordion-up': {
  				from: {
  					height: 'var(--radix-accordion-content-height)'
  				},
  				to: {
  					height: '0'
  				}
  			}
  		},
  		animation: {
  			'accordion-down': 'accordion-down 0.2s ease-out',
  			'accordion-up': 'accordion-up 0.2s ease-out'
  		}
  	}
  },
  plugins: [import("tailwindcss-animate")],
}

