# 🔐 Gerador de Senhas GUI

Gerador de senhas seguras com interface gráfica em **Python + Tkinter**, com opções configuráveis e indicador de força.

## ✨ Funcionalidades

- Geração de senhas usando o módulo `secrets` (criptograficamente seguro, mais indicado que `random` para este fim)
- Comprimento ajustável de 4 a 64 caracteres via slider
- Opções para incluir/excluir maiúsculas, minúsculas, números e símbolos
- Garante ao menos um caractere de cada categoria selecionada
- Indicador visual de força da senha (Fraca / Média / Forte)
- Botão para copiar a senha gerada para a área de transferência

## 🖥️ Pré-requisitos

- Python 3.8+
- Tkinter (incluso na instalação padrão do Python)

## ▶️ Como executar

```bash
python app.py
```

## 📁 Estrutura do projeto

```
gerador-senhas-gui/
├── app.py        # Lógica + interface gráfica
└── README.md
```

## 🛠️ Tecnologias

- Python 3
- Tkinter
- `secrets` (geração segura de aleatoriedade)

## 📌 Possíveis melhorias futuras

- Histórico de senhas geradas (em memória, sem salvar em disco por segurança)
- Verificação de senhas vazadas via API (ex.: Have I Been Pwned)
- Modo de geração de frases-senha (passphrases)

---

Projeto desenvolvido como parte de um portfólio de aplicações Python.
