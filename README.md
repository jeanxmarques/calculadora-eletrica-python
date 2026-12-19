# ⚡ Calculadora Elétrica em Python

Ferramenta de linha de comando que, a partir da **potência (W)**, da **tensão (V)** e do **fator de potência**, calcula a corrente de um circuito monofásico e sugere o **disjuntor** e a **seção do cabo**.

Projeto de [Jean Marques](https://github.com/jeanxmarques) — engenheiro eletricista (SATC) e estudante de Engenharia de Software — unindo engenharia elétrica e programação.

## ✨ Funcionalidades

- Cálculo da corrente do circuito: `I = P / (V × fp)`
- Sugestão de disjuntor comercial com margem de 25% sobre a corrente calculada
- Sugestão da seção do cabo (mm²) a partir de uma tabela simplificada de capacidade de corrente
- Validação de entradas (potência, tensão e fator de potência devem ser maiores que zero)
- Interface simples no terminal, sem bibliotecas externas

## 🛠️ Tecnologias

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

- Python 3 (somente biblioteca padrão)

## ▶️ Como rodar

```bash
git clone https://github.com/jeanxmarques/calculadora-eletrica-python.git
cd calculadora-eletrica-python
python calculadora.py
```

## 💡 Exemplo de uso

Entrada:

```text
Potência (W): 5500
Tensão (V): 220
Fator de potência: 0.92
```

Saída:

```text
Corrente: 27.17 A | Disjuntor sugerido: 40 A | Cabo: 6.0 mm²
```

Conferindo: `I = 5500 / (220 × 0,92) = 27,17 A`. Com a margem de 25%, o disjuntor comercial imediatamente acima é o de **40 A**, e a tabela simplificada indica cabo de **6,0 mm²**.

Outro exemplo: um chuveiro de 7500 W em 220 V (fp = 1) resulta em 34,09 A, disjuntor sugerido de 50 A e cabo de 10,0 mm².

## 🗂️ Estrutura

```text
calculadora-eletrica-python/
├── calculadora.py   # funções de cálculo e interface no terminal
└── README.md
```

As funções principais são `corrente(potencia_w, tensao_v, fp)`, `disjuntor_sugerido(corrente_a)`, `cabo_sugerido(corrente_a)` e `dimensionar(potencia_w, tensao_v, fp)`, que reúne os três resultados.

## 📚 O que aprendi

Juntar engenharia elétrica com programação: fórmulas reais virando código limpo, organizado em funções pequenas e testável.

## 🔭 Próximos passos

- Adicionar testes automatizados das funções de cálculo
- Incluir cálculo de queda de tensão e circuitos trifásicos
- Refinar a tabela de cabos com mais critérios de dimensionamento

## ⚠️ Aviso

Ferramenta de estudo e apoio rápido. Os valores são estimativas simplificadas e **não substituem o projeto elétrico** nem as normas aplicáveis (como a ABNT NBR 5410).

## 📫 Autor

Jean Marques — [GitHub](https://github.com/jeanxmarques) · [LinkedIn](https://www.linkedin.com/in/jeanlmarques/)
