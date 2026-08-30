import React from 'react';

interface TableData {
  ticker: string;
  quantidade: number;
  preco_medio: number;
  preco_atual: number;
  saldo_total: number;
  lucro_prejuizo_pct: number;
  peso_alvo: number;
}

interface ComparativeTableProps {
  titulo: string;
  dados: TableData[];
}

export function ComparativeTable({ titulo, dados }: ComparativeTableProps) {
  return (
    <div className="my-4 overflow-x-auto rounded-xl border bg-white shadow-sm text-gray-800">
      <h3 className="text-lg font-semibold p-4 border-b bg-slate-50">{titulo}</h3>
      <table className="w-full text-left text-sm whitespace-nowrap">
        <thead className="bg-slate-50 text-slate-600 border-b">
          <tr>
            <th className="p-3 font-medium">Ativo</th>
            <th className="p-3 font-medium">Qtd</th>
            <th className="p-3 font-medium">PM (R$)</th>
            <th className="p-3 font-medium">Atual (R$)</th>
            <th className="p-3 font-medium">Saldo (R$)</th>
            <th className="p-3 font-medium">L/P (%)</th>
            <th className="p-3 font-medium">Alvo (%)</th>
          </tr>
        </thead>
        <tbody className="divide-y divide-gray-100">
          {dados.map((row, i) => (
            <tr key={i} className="hover:bg-slate-50/50 transition-colors">
              <td className="p-3 font-semibold text-slate-700">{row.ticker}</td>
              <td className="p-3">{row.quantidade}</td>
              <td className="p-3">{row.preco_medio.toFixed(2)}</td>
              <td className="p-3">{row.preco_atual.toFixed(2)}</td>
              <td className="p-3 font-medium">{row.saldo_total.toFixed(2)}</td>
              <td className={`p-3 font-bold ${row.lucro_prejuizo_pct >= 0 ? 'text-emerald-600' : 'text-rose-600'}`}>
                {row.lucro_prejuizo_pct > 0 ? '+' : ''}{row.lucro_prejuizo_pct.toFixed(2)}%
              </td>
              <td className="p-3">{row.peso_alvo.toFixed(2)}%</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
