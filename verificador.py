import json
import os

# Arquivo com os inscritos
INSCRITOS_FILE = "França Chess/inscritos.json"

# Página de administração do França Chess
ADM_HTML_FILE = "França Chess/adm.html"

# Lista oficial de administradores (apenas Bernardo)
ADM_LIST = "Franca Chess/adm.json"

def carregar_inscritos():
    """Carrega inscritos de um arquivo JSON ou cria um vazio."""
    if not os.path.exists(INSCRITOS_FILE):
        with open(INSCRITOS_FILE, "w", encoding="utf-8") as f:
            json.dump([], f, ensure_ascii=False, indent=2)
        return []
    with open(INSCRITOS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def salvar_inscritos(inscritos):
    """Salva a lista de inscritos no arquivo JSON."""
    with open(INSCRITOS_FILE, "w", encoding="utf-8") as f:
        json.dump(inscritos, f, ensure_ascii=False, indent=2)

def atualizar_adm_html(inscritos):
    """Gera a tabela dos inscritos e coloca dentro do arquivo adm.html."""
    tabela = ""
    for pessoa in inscritos:
        nome = pessoa["nome"]
        nascimento = pessoa["nascimento"]
        telefone = pessoa["telefone"]
        email = pessoa["email"]
        pagou = "✅" if pessoa["pagou"] else "❌"
        adm = "✅ (ADM)" if nome in ADM_LIST else "❌"

        tabela += f"<tr><td>{nome}</td><td>{nascimento}</td><td>{telefone}</td><td>{email}</td><td>{pagou}</td><td>{adm}</td></tr>\n"

    # estrutura básica do adm.html
    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<title>Administração - França Chess</title>
<style>
    body {{
        font-family: Arial, sans-serif;
        background-color: #f0f0f0;
        padding: 20px;
    }}
    h1 {{
        text-align: center;
        background-color: #222;
        color: white;
        padding: 15px;
        border-radius: 8px;
    }}
    table {{
        border-collapse: collapse;
        width: 90%;
        max-width: 800px;
        margin: 20px auto;
        background: white;
        border-radius: 8px;
        overflow: hidden;
        box-shadow: 0 0 10px rgba(0,0,0,0.1);
    }}
    th, td {{
        border: 1px solid #ddd;
        padding: 10px;
        text-align: center;
    }}
    th {{
        background: #222;
        color: white;
    }}
</style>
</head>
<body>
<h1>Painel de Administração - França Chess</h1>
<table>
<tr>
    <th>Nome</th>
    <th>Data de Nascimento</th>
    <th>Telefone</th>
    <th>Email</th>
    <th>Pagamento</th>
    <th>adm</th>
</tr>
{tabela}
</table>
</body>
</html>"""

    with open(ADM_HTML_FILE, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"✅ Página {ADM_HTML_FILE} atualizada com sucesso!")

def adicionar_inscrito():
    """Adiciona um inscrito novo."""
    nome = input("Digite o nome do inscrito: ").strip()
    nascimento = input("Digite a data de nascimento (DD/MM/AAAA): ").strip()
    telefone = input("Digite o telefone: ").strip()
    email = input("Digite o email: ").strip()
    pagou = input("Já pagou? (s/n): ").strip().lower() == "s"

    if not nome:
        print("⚠️ Nome vazio! Operação cancelada.")
        return

    inscritos = carregar_inscritos()
    for pessoa in inscritos:
        if pessoa["nome"] == nome:
            print(f"⚠️ '{nome}' já está na lista.")
            return

    novos_dados = {
        "nome": nome,
        "nascimento": nascimento,
        "telefone": telefone,
        "email": email,
        "pagou": pagou
    }
    inscritos.append(novos_dados)
    salvar_inscritos(inscritos)
    atualizar_adm_html(inscritos)

def remover_inscrito():
    """Remove um inscrito."""
    nome = input("Digite o nome para remover: ").strip()
    inscritos = carregar_inscritos()
    for pessoa in inscritos:
        if pessoa["nome"] == nome:
            inscritos.remove(pessoa)
            salvar_inscritos(inscritos)
            atualizar_adm_html(inscritos)
            print(f"❌ '{nome}' removido.")
            return
    print(f"⚠️ '{nome}' não encontrado.")

def menu():
    while True:
        print("\n=== França Chess - Gestão de Inscritos ===")
        print("1. Adicionar inscrito")
        print("2. Remover inscrito")
        print("3. Atualizar página Adm.html")
        print("4. Sair")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            adicionar_inscrito()
        elif opcao == "2":
            remover_inscrito()
        elif opcao == "3":
            inscritos = carregar_inscritos()
            atualizar_adm_html(inscritos)
        elif opcao == "4":
            print("👋 Encerrando programa...")
            break
        else:
            print("⚠️ Opção inválida!")

if __name__ == "__main__":
    menu()