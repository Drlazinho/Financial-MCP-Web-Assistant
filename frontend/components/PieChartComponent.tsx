import React from 'react';
import { PieChart, Pie, Cell, Tooltip, ResponsiveContainer, Legend } from 'recharts';

interface ChartData {
  name: string;
  value: number;
  percentual_atual: number;
  percentual_alvo: number;
  cotas_sugeridas: number;
}

interface PieChartComponentProps {
  titulo: string;
  dados: ChartData[];
}

// Financial-themed color palette
const COLORS = ['#2563eb', '#059669', '#d97706', '#dc2626', '#7c3aed', '#0891b2', '#be123c', '#15803d'];

export function PieChartComponent({ titulo, dados }: PieChartComponentProps) {
  return (
    <div className="my-4 p-4 rounded-xl border bg-white shadow-sm h-[400px] text-gray-800">
      <h3 className="text-lg font-semibold mb-2">{titulo}</h3>
      <ResponsiveContainer width="100%" height="90%">
        <PieChart>
          <Pie
            data={dados}
            cx="50%"
            cy="50%"
            innerRadius={70}
            outerRadius={110}
            paddingAngle={3}
            dataKey="value"
            label={({ name, percentual_atual }) => `${name} (${percentual_atual}%)`}
            labelLine={false}
          >
            {dados.map((entry, index) => (
              <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
            ))}
          </Pie>
          <Tooltip 
            contentStyle={{ borderRadius: '8px', border: 'none', boxShadow: '0 4px 6px -1px rgb(0 0 0 / 0.1)' }}
            formatter={(value: number, name: string, props: any) => [
              `R$ ${value.toFixed(2)} (Sugerido: comprar ${props.payload.cotas_sugeridas} cotas)`, 
              name
            ]}
          />
          <Legend wrapperStyle={{ paddingTop: '20px' }} />
        </PieChart>
      </ResponsiveContainer>
    </div>
  );
}
