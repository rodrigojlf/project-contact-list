import json

contacts_list = []

# MENU
def menu():
  print("\nEscolha uma opção:\n")
  print("1 - Adicionar contato")
  print("2 - Listar contatos")
  print("3 - Editar contato")
  print("4 - (Des)Favoritar contato")
  print("5 - Listar contatos favoritos")
  print("6 - Deletar contato")
  print("7 - Sair")
  selected_option = input("Digite o número da opção desejada: ")

  if selected_option == "1":
    add_contact()
  elif selected_option == "2":
    show_contacts_list()
    menu()
  elif selected_option == "3":
    choose_contact()
  elif selected_option == "4":
    toggle_favorite()
  elif selected_option == "5":
    show_favorites()
  elif selected_option == "6":
    delete_contact()
  elif selected_option == "7":
    print("\n👋 Encerrando o programa. Até logo!")
    return
  else:
    print("\n❗️ Opção inválida. Por favor, tente novamente.")
    menu()

# ADICIONAR CONTATO
def add_contact():
  name = input("\nDigite o nome do contato: ")
  phone = input("Digite o número de telefone do contato: ")
  email = input("Digite o e-mail do contato: ")
  favorite = input("Deseja marcar este contato como favorito? (s/n): ").lower() == "s"

  contact = {
    "name": name,
    "phone": phone,
    "email": email,
    "favorite": favorite
  }
  contacts_list.append(contact)

  save_contacts_list()

  load_contacts_list()
  print("\n✅ Contato adicionado com sucesso!")
  menu()

# SALVAR CONTATOS
def save_contacts_list():
  try:
    with open("contacts.json", "w") as file:
      json.dump(contacts_list, file)
      file.write("\n")
  except Exception as e:
    print(f"❌ Erro ao salvar o contato: {e}")
    return

# CARREGAR CONTATOS
def load_contacts_list():
  global contacts_list
  try:
    with open("contacts.json", "r") as file:
      contacts_list = json.load(file)
  except (FileNotFoundError, json.JSONDecodeError):
    contacts_list = []
    print("❗️ Nenhum contato encontrado ou arquivo inválido.")

# LISTAR CONTATOS
def show_contacts_list():
  print("\n👥 Lista de contatos:\n")
  if not contacts_list:
    print("❗️ Nenhum contato encontrado.")
  else:
    for i, contact in enumerate(contacts_list, start=1):
      print(f"{i}. Nome: {contact['name']} - Telefone: {contact['phone']} - E-mail: {contact['email']} - Favorito: {'Sim' if contact['favorite'] else 'Não'}")

# ESCOLHER CONTATO
def choose_contact():
  show_contacts_list()

  if not contacts_list:
    menu()
    return
  
  while True:
    try:
      selected_contact_index = int(input("\nDigite o número do contato que deseja editar: ")) - 1
      edit_contact(selected_contact_index)
      break
    except ValueError:
      print("❗️ Opção inválida! Por favor, digite apenas números.")
  print(f"\nContato selecionado: {contacts_list[selected_contact_index]}")

# EDITAR CONTATO
def edit_contact(index: int):
  contact = contacts_list[index]
  print(f"\nContato selecionado: Nome: {contact['name']} - Telefone: {contact['phone']} - E-mail: {contact['email']} - Favorito: {'Sim' if contact['favorite'] else 'Não'}\n")

  contact["name"] = input("Digite o novo nome: (pressione Enter para pular) ") or contact["name"]
  contact["phone"] = input("Digite o novo telefone: (pressione Enter para pular) ") or contact["phone"]
  contact["email"] = input("Digite o novo e-mail: (pressione Enter para pular) ") or contact["email"]

  save_contacts_list()

  print(f"\n🔄 Contato atualizado: Nome: {contact['name']} - Telefone: {contact['phone']} - E-mail: {contact['email']} - Favorito: {'Sim' if contact['favorite'] else 'Não'}")
  menu()

# MOSTRAR FAVORITOS
def show_favorites():
  print("\n⭐️ Lista de contatos favoritos:\n")
  favorite_contacts = [contact for contact in contacts_list if contact["favorite"]]
  if not favorite_contacts:
    print("❗️ Nenhum contato favorito encontrado.")
    menu()
  else:
    for i, contact in enumerate(favorite_contacts, start=1):
      print(f"{i}. Nome: {contact['name']} - Telefone: {contact['phone']} - E-mail: {contact['email']}")
  menu()

# ALTERNAR FAVORITO
def toggle_favorite():
  show_contacts_list()

  if not contacts_list:
    menu()
    return

  while True:
    try:
      selected_contact_input = input("\nDigite o número do contato para alternar o status de favorito: (pressine Enter para retornar ao menu principal) ")

      if selected_contact_input == "":
        print("⏪ Retornando ao menu principal.")
        menu()
        return
    
      if selected_contact_input == "0":
        print("❗️ Opção inválida! Por favor, digite apenas números.")
        continue

      selected_contact_index = int(selected_contact_input) - 1

      if selected_contact_index < 0:
        print("❗️ Opção inválida! Por favor, digite apenas números.")
        continue

      contact = contacts_list[selected_contact_index]
      contact["favorite"] = not contact["favorite"]
      save_contacts_list()
      print(f"\n🔄 Contato atualizado: Nome: {contact['name']} - Telefone: {contact['phone']} - E-mail: {contact['email']} - Favorito: {'Sim' if contact['favorite'] else 'Não'}")
      break
    except (ValueError, IndexError):
      print("❗️ Opção inválida! Por favor, digite apenas números.")
  menu()

# DELETAR CONTATO
def delete_contact():
  show_contacts_list()

  if not contacts_list:
    menu()
    return

  while True:
    try:
      selected_contact_input = input("\nDigite o número do contato que deseja deletar: (pressine Enter para retornar ao menu principal) ")

      if selected_contact_input == "":
        print("⏪ Retornando ao menu principal.")
        menu()
        return
      
      if selected_contact_input == "0":
        print("❗️ Opção inválida! Por favor, digite apenas números.")
        continue

      selected_contact_index = int(selected_contact_input) - 1

      if selected_contact_index < 0:
        print("❗️ Opção inválida! Por favor, digite apenas números.")
        continue

      contact = contacts_list[selected_contact_index]
      contacts_list.pop(selected_contact_index)
      save_contacts_list()
      print(f"\n✅ Contato deletado: Nome: {contact['name']} - Telefone: {contact['phone']} - E-mail: {contact['email']}")
      break
    except (ValueError, IndexError):
      print("❗️ Opção inválida! Por favor, digite apenas números.")
  menu()

# FUNÇÃO PRINCIPAL
def main():
  print("\n✨ Bem vindo ao Projeto Agenda de Contatos! ✨")
  load_contacts_list()
  menu()

# CHAMADA DA FUNÇÃO PRINCIPAL
main()