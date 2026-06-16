Feature: Notificação
  Scenario: Registrar notificação de pedido
    Given uma mensagem de notificação
    When a notificação for registrada
    Then o canal deve ser system
