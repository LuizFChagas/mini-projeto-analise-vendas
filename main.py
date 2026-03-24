import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.ticker as mtick

from gerador_dados import dsa_gera_dados_ficticios


def main():

    df_vendas = dsa_gera_dados_ficticios(500)

    print(df_vendas.shape)
    print(df_vendas.head())
    print(df_vendas.tail())
    print(df_vendas.info())
    print(df_vendas.describe())
    print(df_vendas.dtypes)


    df_vendas['Data_Pedido'] = pd.to_datetime(df_vendas['Data_Pedido'])


    df_vendas['Faturamento'] = df_vendas['Preco_Unitario'] * df_vendas['Quantidade']

    df_vendas['Status_Entrega'] = df_vendas['Estado'].apply(
        lambda estado: 'Rápida' if estado in ['SP', 'RJ', 'MG'] else 'Normal'
    )

    print(df_vendas.info())
    print(df_vendas.head())

    top_10_produtos = df_vendas.groupby('Nome_Produto')['Quantidade'].sum() \
        .sort_values(ascending=False).head(10)

    print(top_10_produtos)

    sns.set_style("whitegrid")
    plt.figure(figsize=(12, 7))

    top_ordenado = top_10_produtos.sort_values()
    ax = top_ordenado.plot(kind='barh', color='skyblue')

    plt.title('Top 10 Produtos Mais Vendidos', fontsize=16)
    plt.xlabel('Quantidade Vendida', fontsize=12)
    plt.ylabel('Produto', fontsize=12)

    for i, valor in enumerate(top_ordenado):
        ax.text(valor + 0.5, i, str(valor), va='center')

    plt.tight_layout()
    plt.show()

    df_vendas['Mes'] = df_vendas['Data_Pedido'].dt.to_period('M')

    faturamento_mensal = df_vendas.groupby('Mes')['Faturamento'].sum()

    faturamento_mensal.index = faturamento_mensal.index.strftime('%Y-%m')

    print(faturamento_mensal.map('R$ {:,.2f}'.format))

    plt.figure(figsize=(12, 6))

    faturamento_mensal.plot(
        kind='line',
        marker='o',
        linestyle='-',
        color='green'
    )

    plt.title('Evolução do Faturamento Mensal', fontsize=16)
    plt.xlabel('Mês', fontsize=12)
    plt.ylabel('Faturamento (R$)', fontsize=12)

    plt.xticks(rotation=45)

    plt.gca().yaxis.set_major_formatter(
        mtick.FuncFormatter(lambda x, _: f'R$ {x:,.0f}')
    )

    for i, valor in enumerate(faturamento_mensal):
        plt.text(i, valor, f'R$ {valor:,.0f}', 
                 ha='center', va='bottom', fontsize=9)

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()