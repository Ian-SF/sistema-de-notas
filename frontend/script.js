let alunos = [];
let indiceEdicao = null;
let nome = document.getElementById("nome");
let nota1 = document.getElementById("nota1");
let nota2 = document.getElementById("nota2");
let botao = document.getElementById("cadastrar");
let listaAlunos = document.getElementById("lista-alunos");
let totalAlunos = document.getElementById("total-alunos");
let totalAprovados = document.getElementById("total-aprovados");
let totalReprovados = document.getElementById("total-reprovados");
let mediaTurma = document.getElementById("media-turma");

async function carregarAlunos(){

    let resposta = await fetch("/api/alunos");

    alunos = await resposta.json();

    mostrarAlunos();
    atualizarPainel();

}

async function excluirAluno(indice){

    let confirmar = confirm("Tem certeza que deseja excluir este aluno?");

    if(confirmar){

        let aluno = alunos[indice];

        let resposta = await fetch(`/api/alunos/${aluno.id}`, {
            method: "DELETE"
        });

        let dados = await resposta.json();

        if(!resposta.ok){
            alert(dados.erro || "Erro ao excluir aluno!");
            return;
        }

        alunos.splice(indice, 1);

        mostrarAlunos();
        atualizarPainel();

        alert(dados.mensagem);
    }
}

function mostrarAlunos(){
    listaAlunos.innerHTML="";
    for(let i=0;i<alunos.length;i++){
        let aluno = alunos[i];

        listaAlunos.innerHTML += `
            <tr>
                <td>${aluno.nome}</td>
                <td>${aluno.nota1}</td>
                <td>${aluno.nota2}</td>
                <td>${aluno.media}</td>
                <td class="${aluno.situacao === 'Aprovado!' ? 'aprovado' : 'reprovado'}">${aluno.situacao}</td>
                <td>
                    <button class="btn-editar" onclick="editarAluno(${i})">Editar</button>
                    <button class="btn-excluir" onclick="excluirAluno(${i})">Excluir</button>
                </td>
            </tr>
            `;
    
    }
}

function atualizarPainel(){
    totalAlunos.textContent=alunos.length;

    let aprovados=0;
    let reprovados=0;
    let somaMedias=0;

    for (let i=0;i<alunos.length;i++){
        if(alunos[i].situacao==="Aprovado!"){
            aprovados++;
        }else{
            reprovados++;
        }

        somaMedias+=alunos[i].media;
    }
    totalAprovados.textContent= aprovados;
    totalReprovados.textContent= reprovados;

    if (alunos.length>0){
        let mediaGeral = somaMedias / alunos.length;
        mediaTurma.textContent = mediaGeral.toFixed(1);
    }else{
        mediaTurma.textContent= "0.0"
    }
}

function editarAluno(indice){
    let aluno = alunos[indice];

    indiceEdicao = indice;

    nome.value = aluno.nome;
    nota1.value = aluno.nota1;
    nota2.value = aluno.nota2;
    botao.textContent="Salvar alterações";
}

botao.addEventListener("click", async function(){

    let nomeAluno = nome.value;
    if(nomeAluno ===""){
        alert("Digite o nome do aluno!");
        return;
    }

    if(nota1.value === "" || nota2.value === ""){
        alert("Preencha as duas notas!");
        return;
    }
    let primeiraNota = Number(nota1.value);
    let segundaNota = Number(nota2.value);

    if(primeiraNota < 0 || primeiraNota > 10 || segundaNota <0 || segundaNota > 10){
        alert("As notas devem estar entre 0 e 10!");
        return;
    }

    let media = (primeiraNota + segundaNota)/2;
    let situacao;

    if(media>=7){
        situacao="Aprovado!";
    }else{
        situacao="Reprovado!";
    }

    let aluno = {
        nome: nomeAluno,
        nota1: primeiraNota,
        nota2: segundaNota,
        media: media,
        situacao: situacao
    };

if(indiceEdicao === null){

    try {
        let resposta = await fetch("/api/alunos", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(aluno)
        });

        let dados = await resposta.json();

        if (!resposta.ok) {
            throw new Error(dados.erro || "Erro ao cadastrar aluno!");
        }

        aluno.id = dados.id;

        alunos.push(aluno);

        alert(dados.mensagem);

    } catch (erro) {
        alert("Erro ao cadastrar: " + erro.message);
        return;
    }

}else{

    try {

        let alunoAtual = alunos[indiceEdicao];

        let resposta = await fetch(`/api/alunos/${alunoAtual.id}`, {
            method: "PUT",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(aluno)
        });

        let dados = await resposta.json();

        if(!resposta.ok){
            throw new Error(dados.erro || "Erro ao editar aluno!");
        }

        alunos[indiceEdicao] = {
            ...aluno,
            id: alunoAtual.id
        };

        indiceEdicao = null;
        botao.textContent = "Cadastrar aluno";

        alert(dados.mensagem);

    } catch(erro) {
        alert("Erro ao editar: " + erro.message);
        return;
    }

}

    atualizarPainel();
    mostrarAlunos();

    nome.value = "";
    nota1.value = "";
    nota2.value = "";
    
    console.log(nomeAluno);
    console.log(primeiraNota);
    console.log(segundaNota);
    console.log("Média",media);
    console.log("Situação",situacao);
    console.log(alunos);
});

carregarAlunos()

fetch("/api/teste")
    .then(resposta => resposta.json())
    .then(dados => {
        console.log(dados.mensagem);
    });