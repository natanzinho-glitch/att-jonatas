import sqlite3

# Conectar ao banco
conn = sqlite3.connect("loja_select.db")
cursor = conn.cursor()

# Remover tabelas antigas
cursor.execute("DROP TABLE IF EXISTS venda")
cursor.execute("DROP TABLE IF EXISTS produto")
cursor.execute("DROP TABLE IF EXISTS cliente")

# Criar tabelas
cursor.execute("""
CREATE TABLE cliente (
    id_cliente INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    cidade TEXT NOT NULL
)
""")

cursor.execute("""
CREATE TABLE produto (
    id_produto INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    preco REAL NOT NULL,
    estoque INTEGER NOT NULL
)
""")

cursor.execute("""
CREATE TABLE venda (
    id_venda INTEGER PRIMARY KEY AUTOINCREMENT,
    id_cliente INTEGER NOT NULL,
    valor REAL NOT NULL,
    data_venda TEXT NOT NULL,
    FOREIGN KEY (id_cliente) REFERENCES cliente(id_cliente)
)
""")

# Inserir dados
clientes = [
    ("Ana Silva", "Macapá"),
    ("Bruno Costa", "Santana"),
    ("Carlos Almeida", "Macapá"),
    ("Mariana Souza", "Belém"),
    ("João Silva", "Santana"),
    ("Fernanda Lima", "Macapá"),
    ("Amanda Rocha", "Belém"),
    ("Pedro Martins", "Oiapoque"),
    ("Lucas Ferreira", "Macapá"),
    ("Aline Santos", "Santana")
]

produtos = [
    ("Notebook Dell", 3500.00, 8),
    ("Mouse Gamer", 120.00, 25),
    ("Teclado Mecânico", 280.00, 15),
    ("Monitor 24 Polegadas", 900.00, 6),
    ("Cabo HDMI", 35.00, 50),
    ("Headset Bluetooth", 180.00, 12),
    ("Mousepad Grande", 45.00, 30),
    ("Memória RAM 8GB", 250.00, 10),
    ("SSD 480GB", 320.00, 4),
    ("Webcam Full HD", 210.00, 7),
    ("Microfone USB", 450.00, 3),
    ("Carregador Universal", 85.00, 18)
]

vendas = [
    (1, 3500.00, "2026-05-01"),
    (2, 120.00, "2026-05-02"),
    (3, 900.00, "2026-05-03"),
    (1, 280.00, "2026-05-04"),
    (5, 35.00, "2026-05-05"),
    (6, 180.00, "2026-05-06"),
    (7, 320.00, "2026-05-07"),
    (8, 450.00, "2026-05-08")
]

cursor.executemany("INSERT INTO cliente (nome, cidade) VALUES (?, ?)", clientes)
cursor.executemany("INSERT INTO produto (nome, preco, estoque) VALUES (?, ?, ?)", produtos)
cursor.executemany("INSERT INTO venda (id_cliente, valor, data_venda) VALUES (?, ?, ?)", vendas)

conn.commit()

# Função para executar e mostrar resultados
def mostrar(titulo, query):
    print(f"\n--- {titulo} ---")
    cursor.execute(query)
    for linha in cursor.fetchall():
        print(linha)

# Executando os SELECTs

mostrar("1. Todos os clientes", "SELECT * FROM cliente")
mostrar("2. Todos os produtos", "SELECT * FROM produto")
mostrar("3. Nome e preço dos produtos", "SELECT nome, preco FROM produto")
mostrar("4. Produtos com preço > 100", "SELECT * FROM produto WHERE preco > 100")
mostrar("5. Produtos com preço < 500", "SELECT * FROM produto WHERE preco < 500")
mostrar("6. Clientes de Macapá", "SELECT * FROM cliente WHERE cidade = 'Macapá'")
mostrar("7. Produtos com estoque > 10", "SELECT * FROM produto WHERE estoque > 10")
mostrar("8. Produtos com preço > 100 e estoque > 5", "SELECT * FROM produto WHERE preco > 100 AND estoque > 5")
mostrar("9. Produtos com preço < 50 ou estoque > 20", "SELECT * FROM produto WHERE preco < 50 OR estoque > 20")
mostrar("10. Clientes que começam com A", "SELECT * FROM cliente WHERE nome LIKE 'A%'")
mostrar("11. Produtos com 'note' no nome", "SELECT * FROM produto WHERE nome LIKE '%note%'")
mostrar("12. Produtos entre 100 e 500", "SELECT * FROM produto WHERE preco BETWEEN 100 AND 500")
mostrar("13. Produtos por preço crescente", "SELECT * FROM produto ORDER BY preco ASC")
mostrar("14. Produtos por preço decrescente", "SELECT * FROM produto ORDER BY preco DESC")
mostrar("15. Clientes ordenados por nome", "SELECT * FROM cliente ORDER BY nome ASC")
mostrar("16. Produtos por preço desc e nome asc", "SELECT * FROM produto ORDER BY preco DESC, nome ASC")

# Fechar conexão
conn.close()

print("\nBanco de dados criado e consultas executadas com sucesso!")