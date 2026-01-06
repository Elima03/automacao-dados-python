from pathlib import Path
import pandas as pd

from pathlib import Path
import pandas as pd

# Pasta base do projeto
BASE_DIR = Path(__file__).resolve().parent.parent

# Caminhos
data_path = BASE_DIR / "data" / "vendas.csv"
output_path = BASE_DIR / "output" / "resumo_vendas.csv"

# Leitura
df = pd.read_csv(data_path)

# Agrupamento por produto
resumo = (
    df.groupby("produto", as_index=False)["valor"]
    .sum()
)

# Ordenar do mais vendido para o menos vendido
resumo = resumo.sort_values(by="valor", ascending=False)

# Criar coluna de percentual
total_vendas = resumo["valor"].sum()
resumo["percentual_total"] = (resumo["valor"] / total_vendas * 100).round(2)

# Salvar resultado
resumo.to_csv(output_path, index=False)

print("Relatório gerado com sucesso!")

