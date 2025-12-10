console.log(`Trabalhando com condicionais`);

const listaDeDestinos = new Array(
    `Salvador`,
    `São Paulo`,
    `Rio de Janeiro`
);

const idadeComprador = 15;
const acompanhado = true;
console.log("Destinos possíveis");
console.log(listaDeDestinos);

// if(idadeComprador >= 18){
//     console.log("Comprador de maior de idade");
// }
// else if(acompanhado == true){
//     console.log("Pode comprar mesmo assim por estar acompanhado ");
// }
// else{
//     console.log("Não é comprador de maior de idade");
// }

if(idadeComprador >= 18  && acompanhado == true){
        console.log("Comprando passagem");
    }
    else{
        console.log("Não é comprador de maior de idade");
    }
    
