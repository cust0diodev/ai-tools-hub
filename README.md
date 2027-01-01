# AI Tools Hub

Painel central das ferramentas internas que construo. Nasceu de um incômodo simples: ferramenta pequena falha em silêncio, e ninguém percebe até alguém precisar dela.

## O que ele faz

- Registra cada ferramenta com rotina, responsável e critério de saúde.
- Roda health checks e mostra três estados: ok, atenção e erro. Sem maquiagem — se a checagem não conseguiu verificar, isso aparece como problema, não como sucesso.
- Consolida placar e histórico, e só alerta quando algo piora. Alerta que dispara à toa vira ruído e todo mundo ignora.
- Recebe pedidos em linguagem natural, monta um plano de delegação entre as ferramentas e segura qualquer passo que escreva até ter aprovação.

## Rodando

```bash
python3 -m unittest discover -s tests -v
python3 scripts/run.py
```

## Estado atual

Núcleo em Python, sem dependências, rodando em memória neste repositório. As integrações de cada ferramenta vivem nos projetos delas.

## Na prática

O princípio de saúde por dependência também orienta a operação da BACCA: a página de um produto pode abrir enquanto um serviço por trás dela está indisponível. As verificações precisam distinguir disponibilidade da página e saúde do serviço, sem enviar solicitações reais apenas para testar. Este núcleo continua sendo o exemplo em memória, não o monitor privado de produção.

[Portfólio de soluções BACCA](https://portfolio.baccacompany.tech/)
