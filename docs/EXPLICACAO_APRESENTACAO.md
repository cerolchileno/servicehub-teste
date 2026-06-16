# Explicação para apresentação — ServiceHub V2

O ServiceHub V2 é uma plataforma de marketplace de serviços. O problema escolhido é a dificuldade que clientes e prestadores têm para organizar pedidos feitos por mensagens, ligações ou anotações manuais. A solução centraliza a solicitação, o aceite e o acompanhamento dos serviços em uma aplicação web.

A solução foi dividida em microsserviços: frontend, auth-service, request-service, notification-service e PostgreSQL. Essa divisão permite separar autenticação, gestão de pedidos, notificações e interface visual.

A arquitetura dos microsserviços segue Arquitetura Limpa, com separação entre domain, application, infrastructure e presentation. A camada de domínio concentra entidades e contratos. A camada de aplicação possui os casos de uso. A infraestrutura contém banco de dados e repositórios concretos. A apresentação expõe os endpoints FastAPI.

Os princípios SOLID aparecem na separação de responsabilidades, no uso de interfaces de repositório, na dependência de abstrações e na facilidade de adicionar novas regras sem alterar o núcleo do sistema.

Os padrões de projeto utilizados foram Repository, Strategy, Factory e DTO. O Repository isola o banco de dados. O Strategy define regras de prioridade. O Factory escolhe a estratégia adequada. O DTO organiza dados de entrada e saída.

O TDD é demonstrado pelos testes unitários com Pytest, validando cadastro/login, criação de solicitações, cálculo de prioridade e aceite de serviços. O BDD é demonstrado pelos cenários escritos com Behave, descrevendo comportamentos do ponto de vista do usuário.

O Docker Compose executa todos os serviços juntos, garantindo ambiente padronizado. O deploy pode ser realizado no Render e Vercel, disponibilizando a aplicação online para avaliação.
