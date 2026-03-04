// JavaScript — Primeiro Programa
// Data: 03/03/2026

console.log("=".repeat(40));
console.log("  BEM-VINDO AO MEU ESTUDO DE JAVASCRIPT!");
console.log("=".repeat(40));

// Variáveis
let nome = "Luiz";
const anoInicio = 2026;

console.log(`\nOlá, ${nome}!`);
console.log(`Você começou a estudar em ${anoInicio}. Que incrível! 🚀`);

// Tipos de dados
let numero = 42;
let decimal = 3.14;
let texto = "Programação é incrível!";
let booleano = true;

console.log("\n--- Tipos de Dados ---");
console.log(`Número inteiro: ${numero}`);
console.log(`Número decimal: ${decimal}`);
console.log(`Texto: ${texto}`);
console.log(`Booleano: ${booleano}`);

// Função simples
function somar(a, b) {
    return a + b;
}

console.log(`\n5 + 3 = ${somar(5, 3)}`);
