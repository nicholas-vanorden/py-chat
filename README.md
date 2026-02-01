# py-chat

A simple **Python client/server chat application** built using raw TCP sockets and threads — all contained in a single file: `chat.py`.

This project is intentionally minimal and easy to read, making it a great learning example for:
- Socket programming in Python
- Basic client/server architecture
- Multithreading for handling multiple clients

---

## Features

- 🧵 Multi-client chat server using threads
- 💬 Real-time message broadcasting
- 👤 Client handles / usernames
- 🖥 Server can send messages to all clients
- 📄 Entire app lives in **one Python file**

---

## How It Works

- The server listens on a TCP socket
- Each connected client runs in its own thread
- Messages from any client are broadcast to all other connected clients
- The server operator can also send messages from the terminal

> ⚠️ Note: This app uses **standard TCP sockets**, not WebSockets. It is intended for learning and local use.

---

## Requirements

- Python 3.8+
- No external dependencies

---

## Getting Started

Clone the repository:

```bash
git clone https://github.com/your-username/py-chat.git
cd py-chat
```

---

## Running the Server

Start the server:

```bash
python chat.py
```

When prompted:

```text
Start server or client? (s/c): s
```

The server will listen on:

- Host: `127.0.0.1`
- Port: `5555`

You can type messages directly into the server console to broadcast them to all connected clients.

---

## Running a Client

In a **separate terminal**, start another instance:

```bash
python chat.py
```

When prompted:

```text
Start server or client? (s/c): c
```

Then enter a handle/name:

```text
Client name/handle:
```

Messages you type will be sent to the chat and broadcast to all connected clients.

---

## Example

```text
[LISTENING] Server is listening on 127.0.0.1:5555
[NEW CONNECTION] ('127.0.0.1', 53422) connected.
[Alice] Hello everyone!
[Bob] Hey Alice 👋
```

---

## Configuration

You can change the host and port at the bottom of `chat.py`:

```python
HOST = '127.0.0.1'
PORT = 5555
```

---

## Limitations

- No encryption (plaintext only)
- No authentication
- No persistence or chat history
- Designed for local or trusted networks

---

## Roadmap / Ideas

- Add basic authentication
- Timestamped messages
- Graceful shutdown handling
- Simple GUI or curses-based client
- Optional message history

---

This project is meant to be small, readable, and hackable. If you’re learning Python networking, feel free to fork it and experiment 🚀

