import React from 'react';
import { CheckCircle2, XCircle } from 'lucide-react';

interface MetricCardProps {
  titulo: string;
  dados: Array<{ status: string; mensagem: string; detalhe: string }>;
}

export function MetricCard({ titulo, dados }: MetricCardProps) {
  return (
    <div className="p-4 border rounded-xl bg-white shadow-sm my-2 text-gray-800">
      <div className="flex items-center gap-2 mb-4 border-b pb-2">
        <h3 className="text-lg font-semibold">{titulo}</h3>
      </div>
      <div className="flex flex-col gap-3">
        {dados.map((data, idx) => {
          const isSuccess = data.status === 'sucesso';
          return (
            <div key={idx} className="flex items-start gap-3">
              <div className="mt-1">
                {isSuccess ? <CheckCircle2 className="text-emerald-500 w-5 h-5" /> : <XCircle className="text-rose-500 w-5 h-5" />}
              </div>
              <div>
                <p className="font-medium text-slate-700">{data.mensagem}</p>
                {data.detalhe && <p className="text-sm text-gray-500">{data.detalhe}</p>}
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
