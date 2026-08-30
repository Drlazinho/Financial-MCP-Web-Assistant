import type { Metadata } from 'next'
import './globals.css'

export const metadata: Metadata = {
  title: 'Financial MCP Web Assistant',
  description: 'AI chat interface for finance, investments, and portfolio management.',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="pt-BR">
      <body>{children}</body>
    </html>
  )
}
