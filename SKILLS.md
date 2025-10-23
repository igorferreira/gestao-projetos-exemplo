# Instalação de Skills do Claude Code

Este projeto utiliza **skills especializadas** do Claude Code para automação de documentos. Skills são extensões que ampliam as capacidades do Claude Code CLI, permitindo geração e manipulação de arquivos em formatos como Excel, Word, PowerPoint e PDF.

## O que são Skills?

Skills são pacotes de funcionalidades pré-construídas que você pode instalar no Claude Code para realizar tarefas específicas. Elas são mantidas pela comunidade e disponibilizadas em [AITMPL.com](https://www.aitmpl.com/skills).

## Skills Utilizadas neste Projeto

Este projeto usa 4 skills essenciais para geração automática de documentos:

### 📊 1. XLSX Skill - Manipulação de Planilhas Excel

**Funcionalidades:**
- Criar planilhas do zero com formatação profissional
- Ler e analisar dados de arquivos Excel existentes
- Aplicar fórmulas, cores e estilos
- Gerar relatórios financeiros e dashboards

**Link:** https://www.aitmpl.com/component/skill/xlsx

---

### 📄 2. DOCX Skill - Criação de Documentos Word

**Funcionalidades:**
- Criar documentos Word profissionais
- Editar documentos existentes preservando formatação
- Adicionar tabelas, imagens e gráficos
- Gerar relatórios consolidados

**Link:** https://www.aitmpl.com/component/skill/docx

---

### 🎨 3. PPTX Skill - Geração de Apresentações PowerPoint

**Funcionalidades:**
- Criar apresentações do zero
- Adicionar slides com layouts profissionais
- Inserir gráficos, imagens e tabelas
- Exportar apresentações para diferentes formatos

**Link:** https://www.aitmpl.com/component/skill/pptx

---

### 📑 4. PDF Skill - Processamento de Arquivos PDF

**Funcionalidades:**
- Extrair texto e dados de PDFs
- Criar PDFs a partir de outros formatos
- Preencher formulários PDF
- Mesclar e dividir documentos PDF

**Link:** https://www.aitmpl.com/component/skill/pdf-anthropic

---

## Como Instalar as Skills

### Pré-requisitos

1. **Claude Code CLI instalado**
   ```bash
   # Verifique se está instalado
   claude --version
   ```

2. **Conta Anthropic ativa** com acesso ao Claude Code

### Passo 1: Acessar o Site AITMPL

Acesse [https://www.aitmpl.com/skills](https://www.aitmpl.com/skills) para ver todas as skills disponíveis.

### Passo 2: Instalar uma Skill

Para cada skill que você deseja usar, clique no link da skill e siga as instruções de instalação fornecidas na página.

**Método Geral de Instalação:**

```bash
# Navegue até o diretório do seu projeto
cd /caminho/para/seu/projeto

# Execute o comando de instalação da skill (exemplo para XLSX)
claude skill install https://www.aitmpl.com/component/skill/xlsx
```

### Passo 3: Verificar Instalação

Após instalar as skills, você pode verificar quais estão disponíveis:

```bash
claude skill list
```

### Passo 4: Usar as Skills

Dentro do Claude Code CLI, você pode invocar as skills instaladas. Exemplo:

```bash
# Inicie o Claude Code
claude

# Dentro do CLI, use comandos como:
# "Crie uma planilha Excel com os dados financeiros do projeto"
# "Gere um documento Word com o relatório consolidado"
# "Crie uma apresentação PowerPoint resumindo os projetos"
```

## Instalação Rápida - Todas as Skills deste Projeto

Para instalar todas as skills utilizadas neste projeto de uma vez, execute:

```bash
# Certifique-se de estar no diretório do projeto
cd gestao-projetos-exemplo

# Instale as 4 skills
claude skill install https://www.aitmpl.com/component/skill/xlsx
claude skill install https://www.aitmpl.com/component/skill/docx
claude skill install https://www.aitmpl.com/component/skill/pptx
claude skill install https://www.aitmpl.com/component/skill/pdf-anthropic
```

## Exemplos de Uso

### Gerar Planilha Excel

```
Você: "Usando a skill XLSX, crie uma planilha com:
- Aba 1: Resumo executivo dos 5 projetos
- Aba 2: Detalhamento financeiro
- Aba 3: Timeline dos projetos"
```

### Criar Documento Word

```
Você: "Usando a skill DOCX, gere um relatório consolidado incluindo:
- Capa profissional
- Sumário executivo
- Detalhes de cada projeto
- Gráficos e tabelas formatadas"
```

### Gerar Apresentação PowerPoint

```
Você: "Usando a skill PPTX, crie uma apresentação com:
- Slide de título
- Overview dos projetos
- Status financeiro
- Próximos passos"
```

## Estrutura de Arquivos das Skills

Após a instalação, as skills ficam armazenadas em:

```
.claude/
└── skills/
    ├── xlsx/
    │   ├── skill.json
    │   └── ...
    ├── docx/
    │   ├── skill.json
    │   └── ...
    ├── pptx/
    │   ├── skill.json
    │   └── ...
    └── pdf-anthropic/
        ├── skill.json
        └── ...
```

## Documentação Adicional

- **Site Oficial AITMPL:** https://www.aitmpl.com
- **Documentação Claude Code:** https://docs.anthropic.com/claude/docs
- **Comunidade e Suporte:** https://github.com/anthropics/claude-code

## Troubleshooting

### Erro: "Skill not found"

**Solução:** Verifique se a skill foi instalada corretamente com `claude skill list`

### Erro: "Permission denied"

**Solução:** Verifique as permissões do diretório `.claude/` ou execute com sudo (se necessário)

### Skill instalada mas não funciona

**Solução:**
1. Remova a skill: `claude skill remove nome-da-skill`
2. Reinstale: `claude skill install URL-da-skill`
3. Reinicie o Claude Code CLI

---

## 💡 Dica Pro

Combine múltiplas skills em um único comando para automação completa:

```
Você: "Leia os dados dos arquivos .md em projetos/,
gere uma planilha Excel, um documento Word e uma
apresentação PowerPoint com os dados consolidados"
```

O Claude Code usará automaticamente as skills XLSX, DOCX e PPTX para completar esta tarefa!

---

**Atualizado em:** 21/10/2025
