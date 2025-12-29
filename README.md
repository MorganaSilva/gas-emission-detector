# Table of Contents

- [Introdução](#introdução)
- [Como Executar](#como-executar)
- [Funcionalidades](#funcionalidades)
- [Resultados](#resultados)

---

<a name="introdução"/>

# Introdução

Este repositório contém um **sistema de detecção de emissões gasosas visíveis** em imagens e vídeos. Originalmente focado em detecção de violência, o projeto foi adaptado para monitoramento ambiental industrial.

A solução utiliza o **CLIP (Contrastive Language–Image Pretraining)** da OpenAI, que permite a classificação "zero-shot" de imagens através de descrições textuais. Isso possibilita identificar diferentes níveis de opacidade de fumaça, vapores químicos e vapor d'água sem a necessidade de treinamento específico para cada classe.

O sistema funciona **totalmente offline**, garantindo privacidade e baixa latência no processamento.

---

<a name="como-executar"/>

# Como Executar

### 1. Requisitos
- **Sistema Operacional:** Windows, Linux ou macOS  
- **Python:** **Python 3.9** ou superior recomendado
- **Dependências:** Listadas em `requirements.txt`

### 2. Instalar dependências
No seu terminal, execute:
```bash
pip install -r requirements.txt
```

### 3. Executar detecção em imagens
Para processar uma imagem individual ou um diretório completo de imagens:
```bash
python emission_detector.py --input ./caminho/para/imagem_ou_pasta --output ./resultados
```

Argumentos opcionais:
- `--input`: Caminho para um arquivo de imagem ou diretório.
- `--output`: Diretório onde as imagens processadas com anotações serão salvas (padrão: `results/emissions`).

---

<a name="funcionalidades"/>

# Funcionalidades

### 1. Detecção de Emissões Gasosas Visíveis
Identificação automática de:
- **Fumaça densa e fuligem** (Níveis de Ringelmann).
- **Vapores químicos** (emissões coloridas).
- **Vapor d'água** (processos normais/conformidade).

### 2. Escala de Ringelmann Digital
O sistema utiliza descrições baseadas na escala de Ringelmann para classificar a opacidade da fumaça:
- **Ringelmann 0-1:** Conformidade (Vapor ou fumaça leve).
- **Ringelmann 2:** Alerta (Emissão moderada).
- **Ringelmann 3-5:** Violação (Emissão densa/poluição).

### 3. Diferenciação de Processos
O modelo é capaz de diferenciar processos industriais normais (como escape de vapor d'água branco) de emissões poluentes fora de conformidade.

---

<a name="resultados"/>

# Resultados

As imagens processadas são salvas no diretório de saída com anotações indicando a classe detectada, a confiança do modelo e o status de conformidade ambiental.
