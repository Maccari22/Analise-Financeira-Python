"""Comparação opcional: resumo mensal com pandas."""
import pandas as pd

arquivo = pd.read_csv('transacoes.csv', dtype=str, encoding='utf-8-sig')
arquivo['id_num'] = pd.to_numeric(arquivo['id'], errors='coerce')
arquivo['data_dt'] = pd.to_datetime(arquivo['data'], format='%Y-%m-%d', errors='coerce')
arquivo['valor_num'] = pd.to_numeric(arquivo['valor'], errors='coerce')
arquivo['tipo'] = arquivo['tipo'].str.strip().str.lower()
arquivo['cliente_id'] = arquivo['cliente_id'].fillna('').str.strip()
validos = arquivo[(arquivo['id'].fillna('').str.fullmatch(r'\d+')) &
                  arquivo['data_dt'].notna() &
                  (arquivo['data'].str.fullmatch(r'\d{4}-\d{2}-\d{2}')) &
                  (arquivo['cliente_id'] != '') &
                  arquivo['tipo'].isin(['credito', 'debito']) &
                  arquivo['valor_num'].gt(0)].copy()
validos = validos.drop_duplicates('id_num')
validos['mes'] = validos['data_dt'].dt.strftime('%Y-%m')
validos['credito'] = validos['valor_num'].where(validos['tipo'] == 'credito', 0)
validos['debito'] = validos['valor_num'].where(validos['tipo'] == 'debito', 0)
resumo = validos.groupby('mes').agg(quantidade=('id', 'count'), total_credito=('credito', 'sum'), total_debito=('debito', 'sum'), media=('valor_num', 'mean'), maior_valor=('valor_num', 'max'), menor_valor=('valor_num', 'min'))
resumo['saldo'] = resumo['total_credito'] - resumo['total_debito']
print(resumo.round(2).to_string())
