# 🤖 Organizador Inteligente de Google Drive com Claude Code

Um sistema que usa a inteligência do Claude Code para organizar automaticamente seus arquivos do Google Drive. Diferente dos organizadores tradicionais, este analisa o conteúdo real dos arquivos para criar uma estrutura personalizada única para cada usuário.

## 🎯 O que torna este projeto especial

Cada pessoa tem uma forma diferente de trabalhar e organizar seus arquivos. Este sistema entende isso e cria uma organização específica para você:

- 🧠 **Análise Inteligente**: Claude Code lê o conteúdo real dos arquivos
- 🎨 **Estrutura Personalizada**: Cada usuário recebe uma organização diferente
- 🔍 **Contexto Individual**: Identifica padrões específicos do seu trabalho/vida
- 🛡️ **100% Seguro**: Apenas move arquivos, nunca deleta

## 💡 Como fica na prática

Aqui estão alguns exemplos de como o sistema pode organizar arquivos para diferentes perfis:

### 👨‍💼 **Para um Empresário**
```
📁 Drive_Organizado_Claude/
├── 📁 Empresa_TechStartup/
│   ├── 📁 Investidores_e_Funding/
│   ├── 📁 Clientes_Enterprise/
│   ├── 📁 Equipe_e_RH/
│   └── 📁 Estrategia_e_Planejamento/
├── 📁 Parceiros_e_Fornecedores/
└── 📁 Documentos_Pessoais/
```

### 👨‍🎓 **Para um Estudante**
```
📁 Drive_Organizado_Claude/
├── 📁 Faculdade_Engenharia/
│   ├── 📁 Semestre_2024-2/
│   ├── 📁 TCC_Machine_Learning/
│   ├── 📁 Estagio_Google/
│   └── 📁 Projetos_Academicos/
├── 📁 Cursos_Online/
├── 📁 Certificacoes/
└── 📁 Vida_Pessoal/
```

### 👨‍💻 **Para um Freelancer**
```
📁 Drive_Organizado_Claude/
├── 📁 Clientes/
│   ├── 📁 Cliente_Netflix_Projeto_UI/
│   ├── 📁 Cliente_Ambev_Dashboard/
│   └── 📁 Cliente_Itau_Mobile_App/
├── 📁 Portfolio_e_Cases/
├── 📁 Propostas_e_Contratos/
├── 📁 Financeiro_e_Fiscal/
└── 📁 Desenvolvimento_Pessoal/
```

### 👩‍⚕️ **Para um Médico**
```
📁 Drive_Organizado_Claude/
├── 📁 Clinica_Cardiologia/
│   ├── 📁 Protocolos_e_Procedimentos/
│   ├── 📁 Casos_Clinicos/
│   └── 📁 Equipamentos_e_Manutencao/
├── 📁 Formacao_Continuada/
├── 📁 Congressos_e_Eventos/
└── 📁 Administrativo/
```

## ⚡ Como começar

### 1. **Baixe o projeto**
```bash
git clone https://github.com/seu-usuario/organizador-google-drive.git
cd organizador-google-drive
pip install -r requirements.txt
```

### 2. **Configure as credenciais do Google Drive**
1. Vá no [Google Cloud Console](https://console.cloud.google.com/)
2. Crie um novo projeto (ou use um existente)
3. Ative a Google Drive API
4. Crie credenciais OAuth 2.0 para aplicação desktop
5. Baixe o arquivo JSON e renomeie para `credentials.json`
6. Coloque este arquivo na pasta do projeto

### 3. **Execute o sistema**
```bash
python main.py
```

Depois, no Claude Code, você pode pedir algo como:
```
Claude, analise e organize meu Google Drive de forma inteligente

Claude, crie uma estrutura organizacional personalizada para meus arquivos

Claude, organize meu Drive baseado no meu contexto profissional e pessoal
```

## 🧠 Como funciona por baixo dos panos

### **1. Análise Inteligente**
- 📄 Lê conteúdo de PDFs, Docs, planilhas
- 🏷️ Extrai nomes de projetos, clientes, empresas
- 📅 Identifica padrões temporais e contextuais
- 🔗 Detecta relações entre arquivos

### **2. Identificação de Padrões**
- **Profissional**: Nomes de clientes, projetos, contratos
- **Acadêmico**: Disciplinas, professores, instituições
- **Pessoal**: Categorias de vida (saúde, casa, família)
- **Temporal**: Projetos ativos vs arquivados

### **3. Criação da Estrutura**
- 🎯 **Hierarquia Contextual**: Baseada no seu trabalho específico
- 📊 **Categorização Inteligente**: Agrupamentos que fazem sentido para VOCÊ
- 🔢 **Numeração Lógica**: Facilita navegação e priorização
- 📈 **Escalabilidade**: Estrutura cresce com seus projetos

## 🎮 Outros comandos que funcionam bem

### **Se você quer algo mais específico**
```
Claude, identifique todos os meus projetos de consultoria e organize por cliente

Claude, separe meus arquivos acadêmicos por semestre e disciplina  

Claude, organize meus documentos pessoais por categoria (saúde, casa, financeiro)
```

### **Organização por Padrões**
```
Claude, encontre todos os contratos e organize por status (ativo/encerrado)

Claude, agrupe todos os arquivos do projeto X em uma estrutura completa

Claude, organize meus arquivos por urgência e importância
```

### **Limpeza e Otimização**
```
Claude, identifique arquivos duplicados e organize o restante

Claude, archive arquivos antigos e organize apenas os ativos

Claude, crie uma estrutura limpa focada nos meus projetos atuais
```

## 🔧 Funcionalidades Técnicas

### **Para o Claude Code**
```python
# Análise completa personalizada
data = get_drive_analysis(recursive=True)

# Execução de plano personalizado  
result = execute_organization(custom_plan)
```

### **Recursos Avançados**
- ✅ **Detecção de Duplicados**: Encontra arquivos similares
- ✅ **Análise Temporal**: Organiza por períodos relevantes
- ✅ **Contextualização**: Entende relações entre documentos
- ✅ **Backup Automático**: Via versionamento do Google Drive
- ✅ **Logs Detalhados**: Rastreamento completo de mudanças

## 🛡️ Segurança e Privacidade

- 🔒 **Credenciais Locais**: Nunca saem do seu computador
- 🏠 **Dados no Google Drive**: Arquivos permanecem na sua conta
- 🚫 **Zero Deleção**: Sistema apenas move, nunca deleta
- 📋 **Log Completo**: Registro de todas as operações
- ↩️ **Reversível**: Mudanças podem ser desfeitas manualmente

## 🚀 Exemplos de Resultados

### **Antes vs Depois**

**❌ ANTES (Desorganizado):**
```
📁 Meu Drive/
├── contrato_cliente_abc.pdf
├── apresentacao_final.pptx  
├── orcamento_projeto_xyz.xlsx
├── foto_documento_rg.jpg
├── backup_codigos.zip
└── ... 847 outros arquivos misturados
```

**✅ DEPOIS (Personalizado):**
```
📁 Drive_Organizado_Claude/
├── 📁 Projetos_Ativos/
│   ├── 📁 Cliente_ABC_Sistema_ERP/
│   │   ├── 📁 Contratos_e_Propostas/
│   │   ├── 📁 Entregas_e_Apresentacoes/
│   │   └── 📁 Codigos_e_Desenvolvimento/
│   └── 📁 Cliente_XYZ_Ecommerce/
├── 📁 Documentos_Pessoais/
│   ├── 📁 Documentos_Oficiais/
│   └── 📁 Financeiro_Pessoal/
└── 📁 Arquivo_e_Backup/
```

## 🎯 Por Que Usar?

### **🆚 Organizadores Tradicionais**
- ❌ Organizam apenas por tipo de arquivo
- ❌ Estruturas fixas e genéricas  
- ❌ Não entendem contexto

### **✅ Organizador Claude Code**
- ✅ Entende o CONTEÚDO dos arquivos
- ✅ Cria estrutura ÚNICA para você
- ✅ Organização CONTEXTUAL e inteligente

## 🏁 Comece Agora

1. **Clone** este repositório
2. **Configure** as credenciais do Google Drive  
3. **Execute** `python main.py`
4. **Peça** ao Claude Code para organizar seus arquivos
5. **Aproveite** um Google Drive perfeitamente organizado e PERSONALIZADO!

## 🔧 Problemas Comuns e Soluções

### **Erro 403: "The user does not have sufficient permissions"**

Este é o erro mais comum. Acontece quando:

**Problema**: As credenciais OAuth não têm as permissões corretas
**Solução**:
1. No [Google Cloud Console](https://console.cloud.google.com/), vá em **APIs & Services > Credentials**
2. Edite suas credenciais OAuth 2.0
3. Em **Test users**, adicione seu email (o mesmo da conta do Google Drive)
4. Salve as alterações
5. Delete o arquivo `token.pickle` (se existir)
6. Execute `python main.py test` novamente
7. Refaça a autorização no navegador

### **Erro de Autenticação: "credentials.json não encontrado"**
- Certifique-se que o arquivo `credentials.json` está na pasta raiz do projeto
- Verifique se o nome está exato (sem espaços extras)

### **Claude Code não consegue acessar**
- Verifique se o script `python main.py` ainda está rodando
- Teste a conexão com `python main.py test` primeiro
- Se aparecer erro, resolva antes de usar o Claude Code

### **Processo de autorização não abre no navegador**
- Execute o comando em um terminal com interface gráfica
- Se estiver em servidor, use port forwarding ou execute localmente

---

**💡 O segredo:** Este não é apenas um organizador de arquivos - é um assistente pessoal que entende seu trabalho e cria uma organização que faz sentido especificamente para VOCÊ!