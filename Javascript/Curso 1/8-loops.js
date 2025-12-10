console.log(`\n Trabalhando com condicionais`);

const listaDeDestinos = new Array(
    `Salvador`,
    `São Paulo`,
    `Rio de Janeiro`
);

const idadeComprador = 15;
const acompanhado = true;
let temPassagemCOmprada = false;
const destino = "Rio de Janeiro";


console.log("\n Destinos possíveis");
console.log(listaDeDestinos);


const podeComprar = idadeComprador >= 18 || acompanhado == true;

let contador = 0;
let destinoExiste = false;

while(contador<3){
        if (listaDeDestinos[contador] == destino){
            console.log("Destino existe");
            destinoExiste = true;
            break;
        }

    contador += 1;
}

console.log("Destino existe: ", destinoExiste);


for(let cont = 0; cont < 3; cont++){
    if (listaDeDestinos[contador] == destino){
        console.log("Destino existe");
        destinoExiste = true;
        break;
    }
}