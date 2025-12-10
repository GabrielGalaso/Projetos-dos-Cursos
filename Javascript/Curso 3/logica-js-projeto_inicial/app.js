alert('Boas vindas ao jogo do número secreto');
let numeroSecreto = 29;
console.log(numeroSecreto)
let chute




while (chute != numeroSecreto) {
    chute = prompt('Escolha um número entre 1 e 30');

    if (chute == numeroSecreto) {
        alert('Acertou ${numeroSecreto}');
    }
    else {
        alert('Errou')
    }
}

