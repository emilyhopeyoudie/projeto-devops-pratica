# Projeto DevOps - To-Do API

Projeto acadêmico desenvolvido para aplicar conceitos de DevOps na prática.

## Tecnologias

- Python
- FastAPI
- Pytest
- GitHub Actions
- Terraform

## Executar os testes

```bash
pip install -r requirements.txt
python -m pytest -v
```

## Executar a API

```bash
uvicorn app.main:app --reload
```

A documentação interativa fica disponível em `http://127.0.0.1:8000/docs`.

## Infraestrutura como Código

Os arquivos do Terraform estão na pasta `terraform/`.
