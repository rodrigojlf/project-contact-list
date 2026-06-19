# Project: Contact List

This is a simple, command-line contact management application written in Python. It allows users to perform basic CRUD (Create, Read, Update, Delete) operations on a contact list, which is stored locally in a `contacts.json` file.
This project is part of Rocketesat's Python Training program.

## Features

*   **Add Contacts**: Add new contacts with a name, phone number, and email address.
*   **List All Contacts**: View a complete list of all saved contacts.
*   **Edit Contacts**: Modify the details of an existing contact.
*   **Favorite System**: Mark or unmark contacts as favorites.
*   **List Favorites**: Display a filtered list containing only your favorite contacts.
*   **Delete Contacts**: Remove contacts from your list.
*   **Persistent Storage**: All contact information is saved to a `contacts.json` file, so your data persists between sessions.

## Getting Started

Follow these instructions to get a copy of the project up and running on your local machine.

### Prerequisites

*   Python 3.x

### Installation

1.  Clone the repository to your local machine:
    ```sh
    git clone https://github.com/rodrigojlf/project-contact-list.git
    ```
2.  Navigate into the project directory:
    ```sh
    cd project-contact-list
    ```

## Usage

To run the application, execute the `main.py` script from your terminal:

```sh
python main.py
```

The program will start and present a menu with the following options:

```
Escolha uma opção:

1 - Adicionar contato
2 - Listar contatos
3 - Editar contato
4 - (Des)Favoritar contato
5 - Listar contatos favoritos
6 - Deletar contato
7 - Sair
```

Enter the number corresponding to the action you wish to perform and follow the on-screen prompts.

## File Structure

*   `main.py`: The main Python script that contains all the application logic, including the user interface and functions for managing contacts.
*   `contacts.json`: The data file where contacts are stored in JSON format. The application reads from and writes to this file to manage the contact list.
