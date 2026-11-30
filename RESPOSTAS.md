# Respostas — Reflexão sobre os paradigmas

Nome: Lucas Da Silva Martins Dos Santos
Matrícula: 2538103

## 1. Orientação a objetos
A vantagem foi organizar o problema em classes: `ProdutoCestaBasica`,
`ProdutoReduzido` e `ProdutoPadrao` têm cada uma a sua regra, e o polimorfismo
permite calcular o imposto sem verificar o tipo do produto. O encapsulamento
protege os dados, e o `Carrinho` reúne os produtos por composição, com validação
e métodos especiais. A dificuldade foi decidir a responsabilidade de cada classe
e lidar com a quantidade de código para um problema relativamente pequeno.

## 2. Programação funcional
As funções puras são previsíveis e fáceis de testar, pois o resultado depende só
das entradas. `map`, `filter` e `sorted` deixam claro o que está sendo feito com
a lista, e closures e composição permitem reaproveitar funções. A dificuldade foi
trabalhar sem classes e sem laços, além de entender como uma closure guarda um
valor e em que ordem as funções compostas são executadas.

## 3. Comparação
Uma redução de 30% significa pagar 70% da alíquota padrão, ou seja, 17,5% com a
alíquota hipotética de 25%. Na versão OO, eu criaria uma nova subclasse de
`Produto` com essa regra, sem mudar o cálculo do `Carrinho`. Na versão funcional,
criaria a função da nova regra e a incluiria onde a regra é escolhida conforme a
categoria. Considero a OO mais fácil de alterar, porque a mudança fica isolada em
uma classe nova.

## 4. Alíquota zero
A cesta básica segue o mesmo contrato dos outros produtos: ela também responde ao
método `imposto()`, só que o resultado é zero. Assim o `Carrinho` trata todos da
mesma forma, sem um `if` especial. Se a alíquota mudar, basta alterar essa classe.
