# JavaScript — Guia de Estudos

JavaScript é a linguagem da web! Roda no navegador e no servidor (Node.js).

---

## 📌 Sintaxe Básica

### Variáveis
```javascript
let nome = "Luiz";        // pode ser reatribuída
const PI = 3.14159;       // constante (não muda!)
var antigo = "evite usar" // forma antiga

// Tipos
let texto = "Olá";        // string
let numero = 42;          // number
let decimal = 3.14;       // number (JS usa só 'number')
let verdadeiro = true;    // boolean
let nulo = null;          // null (sem valor)
let indefinido;           // undefined (não inicializado)
```

### Saída no Console
```javascript
console.log("Olá, mundo!");
console.log(`Meu nome é ${nome}`);   // template literal
```

### Condicionais
```javascript
let nota = 7.5;

if (nota >= 7) {
    console.log("Aprovado!");
} else if (nota >= 5) {
    console.log("Recuperação");
} else {
    console.log("Reprovado!");
}

// Ternário (forma curta)
let status = nota >= 7 ? "Aprovado" : "Reprovado";
```

### Loops
```javascript
// for clássico
for (let i = 1; i <= 10; i++) {
    console.log(i);
}

// while
let contador = 0;
while (contador < 5) {
    console.log(contador);
    contador++;
}

// for...of (percorrer arrays)
let frutas = ["maçã", "banana", "laranja"];
for (let fruta of frutas) {
    console.log(fruta);
}
```

### Funções
```javascript
// Função tradicional
function somar(a, b) {
    return a + b;
}

// Arrow function (forma moderna)
const subtrair = (a, b) => a - b;

console.log(somar(10, 5));      // 15
console.log(subtrair(10, 5));   // 5
```

### Arrays
```javascript
let numeros = [1, 2, 3, 4, 5];

numeros.push(6);          // adiciona no fim
numeros.pop();            // remove do fim
numeros.unshift(0);       // adiciona no início
numeros.shift();          // remove do início

console.log(numeros.length);    // tamanho

// Métodos funcionais (muito usados!)
let dobros = numeros.map(n => n * 2);
let pares = numeros.filter(n => n % 2 === 0);
let soma = numeros.reduce((acc, n) => acc + n, 0);
```

### Objetos
```javascript
let pessoa = {
    nome: "Luiz",
    idade: 20,
    saudacao: function() {
        return `Olá, sou o ${this.nome}!`;
    }
};

console.log(pessoa.nome);          // Luiz
console.log(pessoa["idade"]);      // 20
console.log(pessoa.saudacao());    // Olá, sou o Luiz!
```

---

## 📚 Recursos JavaScript

- [MDN Web Docs PT-BR](https://developer.mozilla.org/pt-BR/docs/Web/JavaScript)
- [JavaScript.info](https://javascript.info/)
- [freeCodeCamp JS](https://www.freecodecamp.org/learn/javascript-algorithms-and-data-structures/)
