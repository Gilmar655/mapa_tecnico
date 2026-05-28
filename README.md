# Mapa Interativo de Projetos por Técnico

Mapa interativo criado para visualização dos projetos por técnico, utilizando as coordenadas da planilha `hoje_28-05-2026.xlsx`.

## Arquivos do pacote

- `index.html` — página principal para publicar no GitHub Pages.
- `mapa_projetos.html` — mapa interativo Folium pronto para abrir no navegador.
- `gerar_mapa.py` — script Python para regerar o mapa a partir da planilha.
- `dados_projetos_filtrado.csv` — base tratada somente com coordenadas válidas.
- `hoje_28-05-2026.xlsx` — planilha original enviada.
- `requirements.txt` — bibliotecas necessárias para execução local.

## Resumo da base

- Total de linhas com coordenadas válidas: **199**
- Linhas ignoradas por ausência/coordenada inválida: **28**
- Técnicos identificados: **6**
- Data de referência: **28/05/2026**

## Projetos por técnico

| Técnico | Pontos no mapa |
|---|---:|
| Fábio | 47 |
| Michelangelo | 43 |
| Gilmar | 35 |
| Isaac | 28 |
| Silvio | 23 |
| Rogério | 23 |

## Projetos por parceira

| Parceira | Pontos no mapa |
|---|---:|
| Conecta | 105 |
| Start | 91 |
| PSC Alpitel | 3 |

## Como publicar no GitHub Pages

1. Crie um repositório no GitHub.
2. Envie todos os arquivos desta pasta para o repositório.
3. Acesse **Settings > Pages**.
4. Em **Build and deployment**, selecione a branch principal e a pasta `/root`.
5. Salve e abra o link publicado pelo GitHub Pages.

## Como gerar novamente o mapa

```bash
pip install -r requirements.txt
python gerar_mapa.py
```

Após executar, será criado/atualizado o arquivo `mapa_projetos.html`.

## Observação técnica

As linhas com `Latitude` ou `Longitude` preenchidas como `Não encontrado` foram removidas automaticamente do mapa.
