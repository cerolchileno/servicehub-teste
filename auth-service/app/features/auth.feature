Feature: Autenticação de usuários
  Scenario: Cliente cria conta e entra na plataforma
    Given um cliente novo na plataforma
    When o cliente realiza cadastro e login
    Then o sistema deve retornar um token de acesso
