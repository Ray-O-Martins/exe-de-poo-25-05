# exe-de-poo-25-05
# Lista de Exercícios II - Programação Orientada a Objetos em Python:

**Aluno(a):** Rayssa Oliveira Martins das Chagas.

**Matricula:** 22450959.

**Instituição:** Universidade Federal do Amazonas (UFAM) - ICET.

**Curso:** Engenharia de Software.

**Disciplina:** Programação Orientada a Objetos.  

**Professor:** Alternei Brito.
***


# Esta atividade foi desenvolvida com o objetivo de praticar os conceitos de Programação Orientada a Objetos em Python, utilizando:

**• Classes Abstratas (ABC):** São classes que servem de base para outras classes seguirem um modelo.

**• Herança:** Quando uma classe copia características e funções de outra classe.

**• Polimorfismo:** O mesmo comando pode ter resultados diferentes dependendo da classe.

**• Protocol:** Define regras do que uma classe deve ter para funcionar.

**• Duck Typing:** Se o objeto funciona como esperado, o tipo dele não importa.

**• Sobrescrita de métodos:** Quando uma classe muda um método que herdou de outra.

Todos os exercícios foram implementados na linguagem em **Python**


#  PERGUNTAS TEÓRICAS DAS QUESTÕES: 

QUESTÃO 1

### 1.1 **Qual é a classe abstrata do sistema?**

**Resposta**: A classe abstrata do sistema é `Midia`, pois ela foi criada para servir como base para os outros tipos de mídia do sistema.

---

### 1.2 **Onde aparece a hierarquia?**

**Resposta**: A hierarquia aparece nas classes `Video`, `Podcast` e `TxtNarrado`, que herdam características da classe `Midia`.

---

### 1.3 **Onde aparece o polimorfismo?**

**Resposta**: O polimorfismo aparece quando o método `reproduzir()` é chamado para diferentes objetos, fazendo com que cada mídia execute o método de uma forma diferente.

---

### 1.4 **Por que Midia não deveria ser instanciada diretamente?**

**Resposta**: Porque a classe `Midia` foi criada apenas como modelo para as outras classes e possui método abstrato, então ela não representa uma mídia específica.

---

QUESTÃO 2

### 2.1 **Qual é a superclasse da hierarquia?**

**Resposta**: A superclasse da hierarquia é `Funcionario`, pois ela reúne os atributos e métodos comuns utilizados pelos outros tipos de funcionários.

---

### 2.2 **Quais são as subclasses?**

**Resposta**: As subclasses são `FuncionarioAssalariado`, `FuncionarioHorista` e `FuncionarioComissionado`, que herdam características da classe `Funcionario`.

---

### 2.3 **Onde ocorre sobrescrita?**

**Resposta**: A sobrescrita ocorre no método `calcular_pagamento()`, pois cada subclasse implementa esse método de uma forma diferente.

---

### 2.4 **Onde ocorre polimorfismo?**

**Resposta**: O polimorfismo ocorre quando o método `calcular_pagamento()` é chamado para diferentes tipos de funcionários, fazendo com que cada objeto execute sua própria implementação.

---

### 2.5 **Qual a vantagem de usar ABC nesse caso?**

**Resposta**: A vantagem de utilizar ABC é garantir que todas as subclasses implementem obrigatoriamente o método `calcular_pagamento()`, deixando o sistema mais organizado e padronizado.

---

QUESTÃO 3

### 3.1 **Qual classe representa o contrato formal?**

**Resposta**: A classe `Notificador` representa o contrato formal do sistema, pois define o método obrigatório `notificar()` para todas as subclasses.

---

### 3.2 **Onde há polimorfismo?**

**Resposta**: O polimorfismo acontece quando o método `notificar()` é chamado para diferentes tipos de notificadores, fazendo com que cada um envie a mensagem de uma forma diferente.

---

### 3.3 **Por que faz sentido usar ABC nesse caso?**

**Resposta**: Faz sentido usar ABC porque todas as classes de notificadores precisam obrigatoriamente seguir o mesmo padrão e implementar o método `notificar()`.

---

### 3.4 **O que aconteceria se uma subclasse de Notificador não implementasse notificar()?**

**Resposta**: O Python geraria um erro ao tentar criar um objeto dessa classe, pois o método abstrato obrigatório não teria sido implementado.

---

QUESTÃO 4

### 4.1 **Onde está o contrato nesse caso?**

**Resposta**: O contrato está no `Protocol` chamado `Imprimivel`, pois ele define que as classes precisam possuir o método `imprimir()` para funcionar no sistema.

---

### 4.2 **Por que as classes podem funcionar sem herdar explicitamente do protocolo?**

**Resposta**: Porque o `Protocol` verifica apenas se a classe possui o método necessário, não sendo obrigatório utilizar herança.

---

### 4.3 **Esse caso se aproxima mais de ABC ou de duck typing?**

**Resposta**: Esse caso se aproxima mais de duck typing, pois o importante é que a classe tenha o método esperado funcionando.

---

### 4.4 **Qual a principal diferença entre esse caso e o da Questão 1?**

**Resposta**: Na Questão 1 foi utilizada uma classe abstrata com herança obrigatória. Já na Questão 4 as classes funcionam apenas implementando o método necessário, sem precisar herdar diretamente do protocolo.

---

QUESTÃO 5

### 5.1 **Em qual parte há contrato por herança?**

**Resposta**: O contrato por herança aparece na classe abstrata `Armazenador`, onde as subclasses precisam herdar dela e implementar o método `salvar()`.

---

### 5.2 **Em qual parte há contrato estrutural?**

**Resposta**: O contrato estrutural aparece no `Protocol` chamado `Salvavel`, onde basta a classe possuir o método `salvar()` para funcionar no sistema.

---

### 5.3 **Qual abordagem é mais rígida?**

**Resposta**: A abordagem utilizando ABC é mais rígida, pois exige herança obrigatória da classe abstrata.

---

### 5.4 **Qual abordagem é mais flexível?**

**Resposta**: A abordagem utilizando `Protocol` é mais flexível, pois a classe não precisa herdar diretamente para funcionar.

---

### 5.5 **Em qual situação ABC faz mais sentido? E em qual Protocol faz mais sentido?**

**Resposta**: ABC faz mais sentido quando o sistema precisa de maior controle e padronização entre as classes. Já o `Protocol` faz mais sentido em situações mais flexíveis, onde diferentes classes podem funcionar apenas implementando os métodos necessários.