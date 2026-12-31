# cristianocontreirasgomes1234

🔐 Gerador de Senhas Automático (Arquitetura Modular)

Aplicação de linha de comandos (CLI) desenvolvida em Python para a geração personalizada e automatizada de palavras-passe, estruturada com separação de responsabilidades entre a interface de interação e o núcleo lógico de processamento.

🎯 Visão Geral e Arquitetura

O projeto foi construído seguindo princípios de programação modular, dividindo a aplicação em duas camadas principais para facilitar a manutenção, reutilização de código e escalabilidade:
1. Interface e Controlo de Fluxo (Menu Principal): Responsável por interagir com o utilizador, apresentar as opções disponíveis e validar a escolha pretendida. Este módulo não executa a geração diretamente; em vez disso, importa e invoca as funções do módulo externo.
2. Módulo Núcleo (gerador_de_senha): Diretório/pacote dedicado que encapsula toda a lógica de geração. Contém as funções específicas para construir cada perfil de palavra-passe e devolver o resultado processado ao ficheiro principal.

✨ Funcionalidades Disponíveis

O utilizador tem total flexibilidade para definir o nível de complexidade da senha através de quatro modos de operação:
• Completa (Todos os caracteres): Combina letras maiúsculas, minúsculas, números e símbolos especiais para máxima segurança.
• Numérica: Gera sequências compostas exclusivamente por dígitos (0-9), ideal para PINs ou códigos numéricos.
• Alfabética: Gera palavras-passe constituídas apenas por letras.
• Alfanumérica: Combina letras e números, equilibrando segurança e compatibilidade com sistemas que restringem símbolos.

📂 Estrutura do Projeto

Mostrar código
Transferir SVG do diagrama

🚀 Como Executar

1. Clonar o repositório:bash
git clone https://github.com/SEU-UTILIZADOR/NOME-DO-REPOSITORIO.git
Use o código com cuidado.
2. Aceder ao diretório do projeto:bash
cd NOME-DO-REPOSITORIO
Use o código com cuidado.
3. Executar a aplicação principal:
(Certifica-te de que a pasta choice_passaword se encontra no mesmo diretório raiz para que as importações funcionem corretamente).bash
python3 main.py
Use o código com cuidado.

🛠️ Competências Técnicas Aplicadas

• Linguagem: Python 3
• Conceitos: Modularização de código, importação de pacotes/módulos locais, estruturas condicionais e manipulação de strings.
• Boas Práticas: Separação entre interface do utilizador (UI/CLI) e lógica de negócio.
