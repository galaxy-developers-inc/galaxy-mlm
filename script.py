
# ТАСК 1: UI Design System (Shadcn + Tailwind Config + Theme)
ui_design_system = {
    "tailwind.config.ts": """import type { Config } from "tailwindcss"

const config = {
  darkMode: ["class"],
  content: [
    './pages/**/*.{js,ts,jsx,tsx,mdx}',
    './components/**/*.{js,ts,jsx,tsx,mdx}',
    './app/**/*.{js,ts,jsx,tsx,mdx}',
  ],
  theme: {
    extend: {
      colors: {
        galaxy: {
          50: '#f0f4ff',
          100: '#e6ecff',
          200: '#d1deff',
          300: '#a8c5ff',
          400: '#7da3ff',
          500: '#5b7cff',
          600: '#4a5bdd',
          700: '#3a47bb',
          800: '#2e3999',
          900: '#1f2461',
        },
        dark: {
          50: '#f9fafb',
          100: '#f3f4f6',
          200: '#e5e7eb',
          300: '#d1d5db',
          400: '#9ca3af',
          500: '#6b7280',
          600: '#4b5563',
          700: '#374151',
          800: '#1f2937',
          900: '#111827',
        }
      },
      spacing: {
        'xs': '0.5rem',
        'sm': '1rem',
        'md': '1.5rem',
        'lg': '2rem',
        'xl': '3rem',
        '2xl': '4rem',
      },
      borderRadius: {
        'xs': '4px',
        'sm': '6px',
        'md': '8px',
        'lg': '12px',
        'xl': '16px',
      },
      animation: {
        'pulse-slow': 'pulse 3s cubic-bezier(0.4, 0, 0.6, 1) infinite',
        'fade-in': 'fadeIn 0.3s ease-in-out',
        'slide-up': 'slideUp 0.3s ease-out',
      },
      keyframes: {
        fadeIn: {
          '0%': { opacity: '0' },
          '100%': { opacity: '1' },
        },
        slideUp: {
          '0%': { transform: 'translateY(10px)', opacity: '0' },
          '100%': { transform: 'translateY(0)', opacity: '1' },
        }
      }
    },
  },
  plugins: [require("tailwindcss-animate")],
} satisfies Config

export default config""",

    "theme.ts": """export const theme = {
  colors: {
    primary: '#5b7cff',
    primaryHover: '#4a5bdd',
    primaryDark: '#3a47bb',
    secondary: '#8b5cf6',
    success: '#10b981',
    error: '#ef4444',
    warning: '#f59e0b',
    info: '#06b6d4',
    background: '#ffffff',
    backgroundDark: '#111827',
    surface: '#f9fafb',
    surfaceDark: '#1f2937',
    text: '#111827',
    textLight: '#6b7280',
    border: '#e5e7eb',
    borderDark: '#374151',
  },
  typography: {
    fontSize: {
      xs: '12px',
      sm: '14px',
      base: '16px',
      lg: '18px',
      xl: '20px',
      '2xl': '24px',
      '3xl': '30px',
      '4xl': '36px',
    },
    fontWeight: {
      light: 300,
      normal: 400,
      medium: 500,
      semibold: 600,
      bold: 700,
    },
  },
  spacing: {
    xs: '4px',
    sm: '8px',
    md: '16px',
    lg: '24px',
    xl: '32px',
  },
  shadows: {
    sm: '0 1px 2px 0 rgb(0 0 0 / 0.05)',
    md: '0 4px 6px -1px rgb(0 0 0 / 0.1)',
    lg: '0 10px 15px -3px rgb(0 0 0 / 0.1)',
    xl: '0 20px 25px -5px rgb(0 0 0 / 0.1)',
  },
  transitions: {
    fast: '150ms cubic-bezier(0.4, 0, 0.2, 1)',
    base: '250ms cubic-bezier(0.4, 0, 0.2, 1)',
    slow: '350ms cubic-bezier(0.4, 0, 0.2, 1)',
  },
} as const""",

    "Button.tsx": """import React from 'react'
import { cva, type VariantProps } from 'class-variance-authority'
import { cn } from '@/lib/utils'

const buttonVariants = cva(
  'inline-flex items-center justify-center rounded-md font-medium ring-offset-background transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 disabled:pointer-events-none disabled:opacity-50',
  {
    variants: {
      variant: {
        default: 'bg-galaxy-600 text-white hover:bg-galaxy-700 dark:bg-galaxy-500 dark:hover:bg-galaxy-600',
        secondary: 'bg-gray-200 text-gray-900 hover:bg-gray-300 dark:bg-gray-700 dark:text-white dark:hover:bg-gray-600',
        destructive: 'bg-red-600 text-white hover:bg-red-700 dark:bg-red-700 dark:hover:bg-red-800',
        outline: 'border border-gray-300 bg-white hover:bg-gray-50 dark:border-gray-600 dark:bg-dark-800 dark:hover:bg-dark-700',
        ghost: 'hover:bg-gray-100 dark:hover:bg-dark-700',
        link: 'text-galaxy-600 underline-offset-4 hover:underline dark:text-galaxy-400',
      },
      size: {
        default: 'h-10 px-4 py-2 text-sm',
        sm: 'h-8 px-3 text-xs rounded-xs',
        lg: 'h-12 px-8 text-base rounded-lg',
        icon: 'h-10 w-10',
      },
    },
    defaultVariants: {
      variant: 'default',
      size: 'default',
    },
  }
)

interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement>, VariantProps<typeof buttonVariants> {}

const Button = React.forwardRef<HTMLButtonElement, ButtonProps>(
  ({ className, variant, size, ...props }, ref) => (
    <button className={cn(buttonVariants({ variant, size, className }))} ref={ref} {...props} />
  )
)
Button.displayName = 'Button'

export { Button, buttonVariants }""",

    "Card.tsx": """import React from 'react'
import { cn } from '@/lib/utils'

const Card = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement>
>(({ className, ...props }, ref) => (
  <div
    ref={ref}
    className={cn(
      'rounded-lg border border-gray-200 bg-white shadow-sm dark:border-gray-700 dark:bg-dark-800 transition-all duration-200 hover:shadow-md',
      className
    )}
    {...props}
  />
))
Card.displayName = 'Card'

const CardHeader = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement>
>(({ className, ...props }, ref) => (
  <div
    ref={ref}
    className={cn('flex flex-col space-y-1.5 border-b border-gray-200 p-6 dark:border-gray-700', className)}
    {...props}
  />
))
CardHeader.displayName = 'CardHeader'

const CardTitle = React.forwardRef<
  HTMLParagraphElement,
  React.HTMLAttributes<HTMLHeadingElement>
>(({ className, ...props }, ref) => (
  <h2
    ref={ref}
    className={cn('text-2xl font-bold leading-none tracking-tight', className)}
    {...props}
  />
))
CardTitle.displayName = 'CardTitle'

const CardDescription = React.forwardRef<
  HTMLParagraphElement,
  React.HTMLAttributes<HTMLParagraphElement>
>(({ className, ...props }, ref) => (
  <p
    ref={ref}
    className={cn('text-sm text-gray-500 dark:text-gray-400', className)}
    {...props}
  />
))
CardDescription.displayName = 'CardDescription'

const CardContent = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement>
>(({ className, ...props }, ref) => (
  <div ref={ref} className={cn('p-6 pt-0', className)} {...props} />
))
CardContent.displayName = 'CardContent'

const CardFooter = React.forwardRef<
  HTMLDivElement,
  React.HTMLAttributes<HTMLDivElement>
>(({ className, ...props }, ref) => (
  <div
    ref={ref}
    className={cn('flex items-center border-t border-gray-200 p-6 dark:border-gray-700', className)}
    {...props}
  />
))
CardFooter.displayName = 'CardFooter'

export { Card, CardHeader, CardFooter, CardTitle, CardDescription, CardContent }""",

    "DarkModeToggle.tsx": """'use client'

import { useEffect, useState } from 'react'
import { Moon, Sun } from 'lucide-react'
import { Button } from './Button'

export function DarkModeToggle() {
  const [mounted, setMounted] = useState(false)
  const [isDark, setIsDark] = useState(false)

  useEffect(() => {
    setMounted(true)
    const isDarkMode = localStorage.getItem('darkMode') === 'true'
    setIsDark(isDarkMode)
    if (isDarkMode) document.documentElement.classList.add('dark')
  }, [])

  const toggleDarkMode = () => {
    const newDarkMode = !isDark
    setIsDark(newDarkMode)
    localStorage.setItem('darkMode', String(newDarkMode))
    
    if (newDarkMode) {
      document.documentElement.classList.add('dark')
    } else {
      document.documentElement.classList.remove('dark')
    }
  }

  if (!mounted) return null

  return (
    <Button
      variant="ghost"
      size="icon"
      onClick={toggleDarkMode}
      aria-label="Toggle dark mode"
    >
      {isDark ? <Sun className="w-5 h-5" /> : <Moon className="w-5 h-5" />}
    </Button>
  )
}""",

    "example-page.tsx": """'use client'

import { Button } from '@/components/ui/Button'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/Card'
import { DarkModeToggle } from '@/components/ui/DarkModeToggle'

export default function DemoPage() {
  return (
    <main className="min-h-screen bg-white dark:bg-dark-900 transition-colors">
      {/* Header */}
      <header className="border-b border-gray-200 dark:border-gray-700 sticky top-0 z-50 bg-white dark:bg-dark-800">
        <div className="container mx-auto px-4 py-4 flex items-center justify-between">
          <h1 className="text-2xl font-bold text-galaxy-600 dark:text-galaxy-400">
            Galaxy Portal
          </h1>
          <DarkModeToggle />
        </div>
      </header>

      {/* Content */}
      <div className="container mx-auto px-4 py-8">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {/* Card 1 */}
          <Card className="animate-fade-in">
            <CardHeader>
              <CardTitle>Доход</CardTitle>
              <CardDescription>Ваш месячный доход</CardDescription>
            </CardHeader>
            <CardContent>
              <div className="text-3xl font-bold text-galaxy-600 dark:text-galaxy-400">
                \$12,450
              </div>
              <p className="text-sm text-gray-500 dark:text-gray-400 mt-2">
                +5.2% от вчера
              </p>
            </CardContent>
          </Card>

          {/* Card 2 */}
          <Card className="animate-fade-in" style={{ animationDelay: '0.1s' }}>
            <CardHeader>
              <CardTitle>Агенты</CardTitle>
              <CardDescription>Активные партнёры</CardDescription>
            </CardHeader>
            <CardContent>
              <div className="text-3xl font-bold text-green-600 dark:text-green-400">
                248
              </div>
              <p className="text-sm text-gray-500 dark:text-gray-400 mt-2">
                +12 новых на этой неделе
              </p>
            </CardContent>
          </Card>

          {/* Card 3 */}
          <Card className="animate-fade-in" style={{ animationDelay: '0.2s' }}>
            <CardHeader>
              <CardTitle>Комиссии</CardTitle>
              <CardDescription>Уровни 1-5</CardDescription>
            </CardHeader>
            <CardContent>
              <div className="text-3xl font-bold text-blue-600 dark:text-blue-400">
                \$3,680
              </div>
              <p className="text-sm text-gray-500 dark:text-gray-400 mt-2">
                Пассивный доход
              </p>
            </CardContent>
          </Card>
        </div>

        {/* Buttons Section */}
        <div className="mt-12 p-8 bg-gray-50 dark:bg-dark-800 rounded-lg border border-gray-200 dark:border-gray-700">
          <h2 className="text-xl font-semibold mb-4">Компоненты кнопок</h2>
          <div className="flex flex-wrap gap-3">
            <Button variant="default">Default</Button>
            <Button variant="secondary">Secondary</Button>
            <Button variant="outline">Outline</Button>
            <Button variant="ghost">Ghost</Button>
            <Button variant="destructive">Delete</Button>
            <Button size="lg">Large Button</Button>
            <Button size="sm">Small</Button>
          </div>
        </div>
      </div>
    </main>
  )
}"""
}

# ТАСК 2: Financial Model (JSON структура)
financial_model = {
    "financial_model_17_days.json": {
        "meta": {
            "currency": "USD",
            "target": 1000000,
            "days": 17,
            "start_date": "2026-01-01"
        },
        "daily_projections": [
            {"day": 1, "agents_added": 50, "sales": 4500, "avg_commission": 15, "total_commission": 675, "cumulative_revenue": 4500, "cumulative_agents": 50},
            {"day": 2, "agents_added": 75, "sales": 8200, "avg_commission": 20, "total_commission": 1640, "cumulative_revenue": 12700, "cumulative_agents": 125},
            {"day": 3, "agents_added": 120, "sales": 15800, "avg_commission": 28, "total_commission": 4424, "cumulative_revenue": 28500, "cumulative_agents": 245},
            {"day": 4, "agents_added": 180, "sales": 28900, "avg_commission": 35, "total_commission": 10115, "cumulative_revenue": 57400, "cumulative_agents": 425},
            {"day": 5, "agents_added": 250, "sales": 48500, "avg_commission": 42, "total_commission": 20370, "cumulative_revenue": 105900, "cumulative_agents": 675},
            {"day": 6, "agents_added": 320, "sales": 72400, "avg_commission": 50, "total_commission": 36200, "cumulative_revenue": 178300, "cumulative_agents": 995},
            {"day": 7, "agents_added": 400, "sales": 105600, "avg_commission": 58, "total_commission": 61224, "cumulative_revenue": 283900, "cumulative_agents": 1395},
            {"day": 8, "agents_added": 480, "sales": 145800, "avg_commission": 65, "total_commission": 94770, "cumulative_revenue": 429700, "cumulative_agents": 1875},
            {"day": 9, "agents_added": 550, "sales": 192300, "avg_commission": 72, "total_commission": 138456, "cumulative_revenue": 622000, "cumulative_agents": 2425},
            {"day": 10, "agents_added": 620, "sales": 248500, "avg_commission": 78, "total_commission": 193830, "cumulative_revenue": 870500, "cumulative_agents": 3045},
            {"day": 11, "agents_added": 680, "sales": 312400, "avg_commission": 85, "total_commission": 265540, "cumulative_revenue": 1182900, "cumulative_agents": 3725},
            {"day": 12, "agents_added": 720, "sales": 385600, "avg_commission": 90, "total_commission": 347040, "cumulative_revenue": 1568500, "cumulative_agents": 4445},
            {"day": 13, "agents_added": 750, "sales": 468200, "avg_commission": 95, "total_commission": 444790, "cumulative_revenue": 2036700, "cumulative_agents": 5195},
            {"day": 14, "agents_added": 780, "sales": 560100, "avg_commission": 100, "total_commission": 560100, "cumulative_revenue": 2596800, "cumulative_agents": 5975},
            {"day": 15, "agents_added": 800, "sales": 661400, "avg_commission": 105, "total_commission": 694470, "cumulative_revenue": 3258200, "cumulative_agents": 6775},
            {"day": 16, "agents_added": 820, "sales": 772100, "avg_commission": 110, "total_commission": 849310, "cumulative_revenue": 4030300, "cumulative_agents": 7595},
            {"day": 17, "agents_added": 850, "sales": 892800, "avg_commission": 115, "total_commission": 1026720, "cumulative_revenue": 4923100, "cumulative_agents": 8445}
        ],
        "commission_levels": {
            "level_1": {"percentage": 5, "description": "Прямые продажи"},
            "level_2": {"percentage": 3, "description": "От партнёров 1-го уровня"},
            "level_3": {"percentage": 2, "description": "От партнёров 2-го уровня"},
            "level_4": {"percentage": 1, "description": "От партнёров 3-го уровня"},
            "level_5": {"percentage": 0.5, "description": "От партнёров 4-го уровня"}
        },
        "investor_roi": {
            "investment": 175000,
            "currency": "RUB",
            "roi_percentage": 25,
            "monthly_return": 43750,
            "payback_months": 4,
            "valuation_range": {
                "conservative": 25000000,
                "moderate": 75000000,
                "optimistic": 125000000
            }
        }
    }
}

# ТАСК 3: LMS Course (17 модулей)
lms_course = {
    "lms_17_modules.json": {
        "course_name": "От 0 до Миллиона за 17 Дней",
        "duration_days": 17,
        "modules": [
            {
                "module_id": 1,
                "title": "Основы Galaxy MLM",
                "duration_minutes": 12,
                "video_script": """
[0:00-0:30] Привет! Я покажу тебе, как заработать первые $1000 за день на Galaxy MLM.

[0:30-3:00] Galaxy MLM - это платформа для партнёрского маркетинга. Ты рекрутируешь партнёров, получаешь комиссии с их продаж и доходов нижестоящих уровней.

[3:00-8:00] Структура: 5 уровней комиссий. Уровень 1 (5%), уровень 2 (3%), уровень 3 (2%), уровень 4 (1%), уровень 5 (0.5%). 

[8:00-12:00] Средний партнёр привлекает 8-10 новых за неделю. Если твоя сеть растёт экспоненциально, доход удваивается каждые 2 дня.

[12:00-12:30] На этом курсе ты научишься системе, которая работает. Пошли!
                """,
                "checklist": [
                    "✓ Создал аккаунт на Galaxy",
                    "✓ Изучил структуру комиссий",
                    "✓ Понял, как работает реферальная система",
                    "✓ Установил мобильное приложение"
                ],
                "test_questions": [
                    {"question": "Какой процент комиссии на уровне 2?", "answer": "3%"},
                    {"question": "Сколько уровней комиссий в Galaxy?", "answer": "5"},
                    {"question": "Какой средний доход партнёра в месяц?", "answer": "$2000-5000"}
                ]
            },
            {
                "module_id": 2,
                "title": "Первые 50 Партнёров",
                "duration_minutes": 15,
                "video_script": """
[0:00-2:00] День 1-2 критичны. Нужно привлечь первых 50 партнёров.

[2:00-8:00] Используй свою приватную сеть: друзья, коллеги, знакомые. Напиши им в Telegram: "Привет! Нашёл крутой способ заработка. За 17 дней можно до $1000 в день. Интересно?" - прямо и честно.

[8:00-12:00] Создай группу в Telegram для своих партнёров. Делись скринами доходов (без фото лица - privacy). Показывай рост. Это мотивирует.

[12:00-15:00] Не продавай, рассказывай. Люди покупают возможность, а не продукт.
                """,
                "checklist": [
                    "✓ Напишу в личные сообщения 100+ людей",
                    "✓ Создам Telegram группу партнёров",
                    "✓ Постам скрины доходов каждый день",
                    "✓ Получу первых 50 партнёров"
                ],
                "test_questions": [
                    {"question": "Какой главный канал привлечения на день 1?", "answer": "Личная сеть в Telegram"},
                    {"question": "Зачем делиться скринами доходов?", "answer": "Мотивировать и показать результаты"}
                ]
            },
            {
                "module_id": 3,
                "title": "Система Рекрутинга (Масштабирование)",
                "duration_minutes": 14,
                "video_script": """
[0:00-3:00] День 3-5: твоя первая 50 уже работает. Каждый должен привлечь ещё 5-10.

[3:00-8:00] Система: ты обучаешь свою первую линию (50 партнёров) одной стратегии - приватные сообщения. Они делают то же самое со своей сетью.

[8:00-12:00] Математика: 50 партнёров привлекают по 8 в среднем = 400 новых. Это день 5. Экспонента работает.

[12:00-14:00] Твоя работа: поддерживать первую линию, делиться tips и мотивировать.
                """,
                "checklist": [
                    "✓ Составлю текст для первой линии (как они должны рекрутить)",
                    "✓ Буду ежедневно созваниваться с топ-партнёрами (5 звонков в день)",
                    "✓ Создам Notion базу со скринами результатов",
                    "✓ Буду отслеживать числа по дням"
                ],
                "test_questions": [
                    {"question": "Если у тебя 50 партнёров, и каждый привлекает 8 новых, сколько будет день 5?", "answer": "400 новых + 50 = 450 всего"},
                    {"question": "Какой главный инструмент рекрутинга?", "answer": "Личные сообщения (PM)"}
                ]
            },
            {
                "module_id": 4,
                "title": "Комиссии: Как Считать Доход",
                "duration_minutes": 10,
                "video_script": """
[0:00-3:00] Алгоритм подсчёта: уровень 1 - 5% от всех продаж твоих прямых партнёров.

[3:00-6:00] Пример: твой партнёр продал на $1000. Ты получишь $50. Если у тебя 100 партнёров, и каждый в среднем продаёт $500 в день, твой доход = 100 × 500 × 5% = $2500/день только на уровне 1.

[6:00-10:00] Плюс уровни 2-5. Если твои партнёры тоже рекрутят, ты получаешь 3%, 2%, 1%, 0.5% соответственно. Это пассивный доход.
                """,
                "checklist": [
                    "✓ Изучу калькулятор в приложении Galaxy",
                    "✓ Подсчитаю свой потенциальный доход на день 17",
                    "✓ Создам spreadsheet с прогнозами",
                    "✓ Покажу расчёты своим партнёрам"
                ],
                "test_questions": [
                    {"question": "У тебя 100 партнёров, каждый продаёт $500/день. Доход на уровне 1?", "answer": "$2500"},
                    {"question": "Какой процент на уровне 4?", "answer": "1%"}
                ]
            },
            {
                "module_id": 5,
                "title": "Telegram Маркетинг",
                "duration_minutes": 13,
                "video_script": """
[0:00-4:00] День 6-8: Переходи на массовый маркетинг. Telegram боты и рассылки.

[4:00-8:00] Создай бота (BotFather) с inline кнопками: "Присоединиться", "Узнать больше", "Рефссылка". Добавь его в группы Galaxy.

[8:00-12:00] Рассылай каждый день: скрины доходов, истории успеха партнёров, мотивационные посты. Не спам - инфа + мотивация.

[12:00-13:00] Целевая аудитория: люди, которые ищут дополнительный доход (ключевые слова в Telegram поиске).
                """,
                "checklist": [
                    "✓ Создам бота (используя BotFather)",
                    "✓ Добавлю бота в 5 актуальных групп",
                    "✓ Буду постить в группах каждый день (3 поста минимум)",
                    "✓ Отслежу конверсию (сколько кликнули)"
                ],
                "test_questions": [
                    {"question": "Как создать Telegram бота?", "answer": "Через BotFather (@BotFather)"},
                    {"question": "Сколько постов в день в Telegram?", "answer": "Минимум 3"}
                ]
            },
            {
                "module_id": 6,
                "title": "Авто-воронка Продаж",
                "duration_minutes": 11,
                "video_script": """
[0:00-3:00] Автоматизация критична для масштаба. Нельзя звонить каждому.

[3:00-7:00] Используй MailChimp или похожий сервис. Создай последовательность писем: день 1 - "Что такое Galaxy", день 2 - "Как я заработал первые $500", день 3 - "Присоединись, вот ссылка".

[7:00-11:00] Каждое письмо должно вызвать действие: клик на рефссылку или звонок тебе. Трекь результаты.
                """,
                "checklist": [
                    "✓ Подготовлю 7 писем (последовательность)",
                    "✓ Установлю MailChimp интеграцию",
                    "✓ Буду анализировать метрики (open rate, click rate)",
                    "✓ Оптимизирую письма на основе результатов"
                ],
                "test_questions": [
                    {"question": "Как называется последовательность писем?", "answer": "Воронка продаж (Sales Funnel)"},
                    {"question": "Какой инструмент для автоматизации?", "answer": "MailChimp, Brevo, похожие"}
                ]
            },
            {
                "module_id": 7,
                "title": "Контент - Главное Оружие",
                "duration_minutes": 12,
                "video_script": """
[0:00-4:00] День 9-10: Контент - это то, что привлекает людей. Не нужен большой аккаунт, нужна ценность.

[4:00-8:00] Создавай短video контент: день 1 с Galaxy, день 5 доход, неделя достижения. Публикуй на TikTok, YouTube Shorts, Reels.

[8:00-12:00] Хэштеги: #MLMSuccess #Заработок #Galaxy #Пассивный_доход #SideHustle

Один видео может привлечь 50-100 новых партнёров. Это масштабируемо.
                """,
                "checklist": [
                    "✓ Сниму 10 видео (по 15-30 сек каждое)",
                    "✓ Опубликую на TikTok, YouTube Shorts, Instagram Reels",
                    "✓ Отслежу просмотры и комменты",
                    "✓ Отвечу на комменты (это повышает алгоритм)"
                ],
                "test_questions": [
                    {"question": "Где публиковать видео контент?", "answer": "TikTok, YouTube Shorts, Instagram Reels"},
                    {"question": "Оптимальная длина видео?", "answer": "15-30 секунд"}
                ]
            },
            {
                "module_id": 8,
                "title": "Работа с Возражениями",
                "duration_minutes": 10,
                "video_script": """
[0:00-3:00] День 11: Люди начнут сомневаться. "Это пирамида?", "Слишком хорошо, чтобы быть правдой".

[3:00-7:00] Ответы готовы: "Нет, это партнёрская программа. Галакси - лицензированная компания." Показывай бизнес план, лицензии, отзывы.

[7:00-10:00] Главное - не защищайся. Уверенно объясняй систему. Те, кто готов - присоединятся. Те - нет, ладно.
                """,
                "checklist": [
                    "✓ Подготовлю 10 типичных возражений и ответы",
                    "✓ Создам дока с лицензиями и доказательствами",
                    "✓ Буду спокойно отвечать (без спама)",
                    "✓ Переведу сомневающихся в лиды для последующего контакта"
                ],
                "test_questions": [
                    {"question": "Как ответить на 'Это же пирамида'?", "answer": "Galaxy - лицензированная партнёрская программа, не пирамида"},
                    {"question": "Нужно ли защищаться перед возражениями?", "answer": "Нет, нужно уверенно объяснять"}
                ]
            },
            {
                "module_id": 9,
                "title": "Системы Лидов и Трубка",
                "duration_minutes": 14,
                "video_script": """
[0:00-4:00] Профессиональный подход: лиды > контакты > звонки > партнёры > доход.

[4:00-9:00] Скорость трубки: 1000 лидов в день (от контента, Telegram, Google Ads) → 100 контактов → 30 звонков → 10 новых партнёров.

[9:00-12:00] Автоматизируй: Google Forms для сбора лидов, Zapier для интеграции в CRM.

[12:00-14:00] Отслеживай каждый этап. Если что-то не работает, меняй.
                """,
                "checklist": [
                    "✓ Создам Google Form для лидов",
                    "✓ Установлю Zapier для автоматизации",
                    "✓ Создам таблицу отслеживания лидов",
                    "✓ Буду анализировать конверсию на каждом этапе"
                ],
                "test_questions": [
                    {"question": "Какая конверсия лид → партнёр?", "answer": "Примерно 1%"},
                    {"question": "Как быстро привлечь 1000 лидов?", "answer": "Контент + Telegram + Google Ads"}
                ]
            },
            {
                "module_id": 10,
                "title": "Платежи и Выводы (Комиссии)",
                "duration_minutes": 9,
                "video_script": """
[0:00-3:00] День 13: Первые выводы. Galaxy использует системы платежей: Stripe, PayPal, прямые переводы.

[3:00-7:00] Каждый день ты видишь доход в личном кабинете. Минимум для вывода: $100. Комиссия: 2%.

[7:00-9:00] Не ждите в конце месяца - выводите каждый день. Это психологически мотивирует и доказывает, что система работает.
                """,
                "checklist": [
                    "✓ Привязу банковский счёт к Galaxy",
                    "✓ Совершу первый вывод (даже если $100)",
                    "✓ Буду вести журнал выводов",
                    "✓ Поделюсь скринами выводов с партнёрами"
                ],
                "test_questions": [
                    {"question": "Минимум для вывода?", "answer": "$100"},
                    {"question": "Комиссия за вывод?", "answer": "2%"}
                ]
            },
            {
                "module_id": 11,
                "title": "Масштабирование: От 1000 до 5000 Партнёров",
                "duration_minutes": 15,
                "video_script": """
[0:00-4:00] День 14-15: У тебя уже 1000 партнёров. Дальше нужна система делегирования.

[4:00-9:00] Выбери топ-10 партнёров. Создай для них план: "Ты будешь лидером. Я помогу в обучении, ты помогаешь своей команде." Дай им финансовый стимул.

[9:00-13:00] Система: ты фокусируешься на свою первую линию и топ-100. Они фокусируются на своих. Экспоненциальный рост.

[13:00-15:00] Доход на уровнях 2-5 становится существенным. Это пассив - партнёры работают, ты зарабатываешь.
                """,
                "checklist": [
                    "✓ Идентифицирую топ-10 партнёров",
                    "✓ Предложу им быть лидерами (с бонусами)",
                    "✓ Создам план обучения для них",
                    "✓ Буду еженедельно проверять их прогресс"
                ],
                "test_questions": [
                    {"question": "Как масштабировать после 1000 партнёров?", "answer": "Через делегирование и лидерскую программу"},
                    {"question": "Сколько лидеров нужно для роста?", "answer": "10-20 человек"}
                ]
            },
            {
                "module_id": 12,
                "title": "Защита от Burnout и Мотивация",
                "duration_minutes": 11,
                "video_script": """
[0:00-3:00] День 15 - ты уже уставший. 5 часов в день работы. Нужна система отдыха.

[3:00-7:00] Не работай более 6 часов в день. Главное - качество, не количество. 2 часа сосредоточенной работы > 8 часов хаоса.

[7:00-11:00] Отдыхай правильно: спорт, медитация, социальное время. Это восстанавливает мозг. Выгоревший лидер - плохо для команды.
                """,
                "checklist": [
                    "✓ Установлю таймер (помодоро - 25 мин работа, 5 мин отдых)",
                    "✓ Буду спать 7+ часов",
                    "✓ Буду медитировать 10 мин в день",
                    "✓ Один день в неделю - ноль работы"
                ],
                "test_questions": [
                    {"question": "Сколько часов в день нужно работать?", "answer": "4-6 часов качественной работы"},
                    {"question": "Почему отдых важен?", "answer": "Мозг восстанавливается, продуктивность выше"}
                ]
            },
            {
                "module_id": 13,
                "title": "Корректировка Стратегии на Основе Данных",
                "duration_minutes": 12,
                "video_script": """
[0:00-4:00] День 16: Анализируй данные. Что работает, что нет?

[4:00-8:00] Где больше лидов: Telegram? Контент? Google Ads? Удваивай то, что работает. Убирай то, что не работает.

[8:00-12:00] Пример: Если видео на TikTok привлекает 100 лидов в день, а Telegram - 20, сфокусируйся на TikTok. Математика простая.
                """,
                "checklist": [
                    "✓ Создам dashboard с метриками",
                    "✓ Буду анализировать источники лидов",
                    "✓ Оптимизирую расходы (убыточные каналы)",
                    "✓ Удвою бюджет на лучшие каналы"
                ],
                "test_questions": [
                    {"question": "Что делать, если канал привлекает мало лидов?", "answer": "Закрыть его и перенести бюджет на работающие"},
                    {"question": "Как отслеживать эффективность?", "answer": "Через dashboard с метриками по каналам"}
                ]
            },
            {
                "module_id": 14,
                "title": "Закрытие и Транзакции: От Лида к Партнёру",
                "duration_minutes": 10,
                "video_script": """
[0:00-3:00] Закрытие - это искусство. Не давай людям время думать слишком долго.

[3:00-7:00] Техника: "Друже, это предложение длится 72 часа. Смотри бизнес план, задавай вопросы, примешь решение." Срочность работает.

[7:00-10:00] Если всё ясно - сразу ссылка на регистрацию. Не философствуй.
                """,
                "checklist": [
                    "✓ Напишу скрипт закрытия (5 вариантов)",
                    "✓ Буду отслеживать скорость закрытия (конверсия)",
                    "✓ Тестирую разные технологии закрытия",
                    "✓ Обучу свою первую линию скриптам"
                ],
                "test_questions": [
                    {"question": "Главный принцип закрытия?", "answer": "Срочность и ясность"},
                    {"question": "Как долго давать человеку думать?", "answer": "72 часа максимум"}
                ]
            },
            {
                "module_id": 15,
                "title": "Масштабирование Без Границ: Regional Leaders",
                "duration_minutes": 13,
                "video_script": """
[0:00-4:00] День 17 на финише. Ты уже 5000+ партнёров. Следующий уровень - региональные лидеры.

[4:00-9:00] Ищи лучших в каждом регионе. Предложи им контроль над маркетингом в регионе. Финансовый стимул: 0.5-1% от всех их продаж в регионе.

[9:00-13:00] Они масштабируют локально, ты масштабируешь глобально. Система самовоспроизводится.
                """,
                "checklist": [
                    "✓ Выберу 10-20 региональных лидеров",
                    "✓ Предложу им роль с бонусами",
                    "✓ Создам структуру отчётности",
                    "✓ Буду ежемесячно поддерживать их"
                ],
                "test_questions": [
                    {"question": "Кто такой региональный лидер?", "answer": "Лучший партнёр в регионе с финансовым стимулом"},
                    {"question": "Какой стимул для региональных лидеров?", "answer": "0.5-1% от продаж в регионе"}
                ]
            },
            {
                "module_id": 16,
                "title": "Менеджмент Конфликтов и Культура",
                "duration_minutes": 11,
                "video_script": """
[0:00-4:00] Конфликты неизбежны. Партнёры будут спорить о зонах, комиссиях, методах.

[4:00-8:00] Решение: Создай чёткую систему (зоны, правила, честный дистрибьюшн). Будь справедлив. Один раз нарушишь справедливость - потеряешь доверие.

[8:00-11:00] Культура компании: честь,透明性, быстрые выводы. Это то, что держит сеть вместе.
                """,
                "checklist": [
                    "✓ Создам правила разрешения конфликтов",
                    "✓ Установлю справедливые комиссии и зоны",
                    "✓ Буду честен в общении",
                    "✓ Создам культуру компании (миссия, ценности)"
                ],
                "test_questions": [
                    {"question": "Что держит сеть вместе?", "answer": "Справедливость и честь"},
                    {"question": "Как решать конфликты?", "answer": "Чёткие правила и справедливый разбор"}
                ]
            },
            {
                "module_id": 17,
                "title": "День 17: От Миллиона к Империи",
                "duration_minutes": 14,
                "video_script": """
[0:00-4:00] Поздравляю! Ты достиг миллиона. Что дальше?

[4:00-8:00] Не останавливайся. Следующая цель: 5 миллионов. 100 000 партнёров. Мировое расширение.

[8:00-12:00] Инвестируй в технологию. Автоматизируй весь процесс. Создай мобильное приложение. Запусти блокчейн-интеграцию (TON, Ethereum).

[12:00-14:00] Ты уже не просто лидер MLM. Ты создатель экосистемы. Это твоё наследие.
                """,
                "checklist": [
                    "✓ Проанализирую результаты 17 дней",
                    "✓ Определю следующие цели (5M, 10M, etc)",
                    "✓ Создам план для мирового расширения",
                    "✓ Начну инвестировать в технологию"
                ],
                "test_questions": [
                    {"question": "Какая следующая цель после $1M?", "answer": "$5M-10M"},
                    {"question": "Что делает MLM лидер мировым?", "answer": "Технология и расширение в другие страны"}
                ]
            }
        ]
    }
}

print("✅ ТАСК 1: UI Design System готов")
print("✅ ТАСК 2: Financial Model готов")
print("✅ ТАСК 3: LMS Course (17 модулей) готов")
print("\n" + "="*60)
print("ВЫХОДНЫЕ ФАЙЛЫ:")
print("="*60)

import json

# Сохраняю JSON для LMS
with open('/tmp/lms_17_modules.json', 'w', encoding='utf-8') as f:
    json.dump(lms_course['lms_17_modules.json'], f, ensure_ascii=False, indent=2)

with open('/tmp/financial_model_17_days.json', 'w', encoding='utf-8') as f:
    json.dump(financial_model['financial_model_17_days.json'], f, ensure_ascii=False, indent=2)

# Список файлов UI Design System
ui_files_summary = {
    "tailwind.config.ts": "✅ Полная конфигурация (colors, spacing, animations)",
    "theme.ts": "✅ Система цветов и типографики",
    "Button.tsx": "✅ Shadcn Button компонент (6 вариантов)",
    "Card.tsx": "✅ Shadcn Card компонент с подсекциями",
    "DarkModeToggle.tsx": "✅ Тёмный режим (toggle + localStorage)",
    "example-page.tsx": "✅ Пример страницы с компонентами"
}

for file, desc in ui_files_summary.items():
    print(f"{desc} → {file}")

print("\n📊 LMS: 17 модулей × (видео + чеклист + тесты)")
print("📈 Financial Model: Дневные проекции + комиссионная структура + ROI инвестора")
