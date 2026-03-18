# ✅ Validador de CPF

> Programa que verifica se um CPF digitado pelo usuário é válido ou não!

---

## 📖 Sobre o Projeto

O **Validador de CPF** recebe um número de CPF digitado pelo usuário e verifica se ele é matematicamente válido, seguindo o algoritmo oficial da Receita Federal do Brasil.

O programa detecta CPFs inválidos como sequências repetidas (`111.111.111-11`) e números que não passam no cálculo dos dígitos verificadores.

---

## 🎮 Como Funciona (Exemplo)

```
Digite o CPF (somente números): 12345678909

✅ CPF válido!
```

```
Digite o CPF (somente números): 11111111111

❌ CPF inválido!
```

---

## 🧮 Como a Validação Funciona?

Um CPF tem 11 dígitos no formato `XXX.XXX.XXX-DD`. Os dois últimos dígitos (`DD`) são chamados de **dígitos verificadores** — eles são calculados a partir dos 9 primeiros usando uma fórmula matemática oficial. O programa refaz esse cálculo e compara com os dígitos fornecidos. Se baterem, o CPF é válido!

---

## 🚀 Como Rodar

### Pré-requisitos

Você precisa ter o **Python** instalado na sua máquina.

> Não tem Python? Baixe em: https://www.python.org/downloads/

Para verificar se já está instalado, abra o terminal e digite:

```bash
python --version
```

Se aparecer algo como `Python 3.x.x`, está tudo certo!

---

### Passo a Passo

**1. Clone o repositório:**

```bash
git clone https://github.com/mdudagualberto/checa-cpf-valido-py.git
```

**2. Entre na pasta do projeto:**

```bash
cd checa-cpf-valido-py
```

**3. Execute o programa:**

```bash
python cpf_valido.py
```
---

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Descrição |
|------------|-----------|
| Python 3   | Linguagem de programação utilizada |

Nenhuma biblioteca externa é necessária — só Python puro! ✅

---

## 👤 Autor

Feito por **Maria Eduarda de Oliveira Gualberto**

- GitHub: [@mdudagualberto](https://github.com/mdudagualberto)
