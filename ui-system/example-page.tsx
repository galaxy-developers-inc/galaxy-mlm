'use client'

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
}
