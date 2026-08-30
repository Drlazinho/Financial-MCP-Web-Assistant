import React from 'react';
import { MetricCard } from './MetricCard';
import { ComparativeTable } from './ComparativeTable';
import { PieChartComponent } from './PieChartComponent';

interface Payload {
  tipo_componente: string;
  titulo: string;
  dados: any;
}

export function DynamicRenderer({ payload }: { payload: Payload }) {
  if (!payload || !payload.tipo_componente) return null;

  switch (payload.tipo_componente) {
    case 'card_metrica':
      return <MetricCard titulo={payload.titulo} dados={payload.dados} />;
    case 'tabela_comparativa':
      return <ComparativeTable titulo={payload.titulo} dados={payload.dados} />;
    case 'grafico_pizza':
      return <PieChartComponent titulo={payload.titulo} dados={payload.dados} />;
    default:
      return (
        <div className="p-4 border border-amber-300 bg-amber-50 rounded-xl text-amber-800 my-2 shadow-sm">
          <strong>Aviso:</strong> Componente visual não suportado ({payload.tipo_componente})
        </div>
      );
  }
}
