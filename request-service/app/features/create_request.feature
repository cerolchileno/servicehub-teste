Feature: Marketplace de serviços
  Scenario: Prestador aceita uma solicitação disponível
    Given existe uma solicitação pendente criada por um cliente
    When o prestador aceita a solicitação
    Then a solicitação deve ficar com status accepted
