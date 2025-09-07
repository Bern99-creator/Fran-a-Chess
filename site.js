// site.js - França Chess

// Constante para o ADM
const ADM = "Bernardo";

// --- Funções genéricas ---
function carregarInscricoes() {
  return JSON.parse(localStorage.getItem("inscricoes")) || [];
}

function salvarInscricoes(inscricoes) {
  localStorage.setItem("inscricoes", JSON.stringify(inscricoes));
}

// --- Função para adicionar novo inscrito ---
function adicionarInscrito(nome, email, telefone) {
  let inscricoes = carregarInscricoes();
  const novo = { nome, email, telefone, pago: false };
  inscricoes.push(novo);
  salvarInscricoes(inscricoes);
}

// --- Função para ADM excluir inscrição ---
function excluirInscricao(index) {
  let inscricoes = carregarInscricoes();
  inscricoes.splice(index, 1);
  salvarInscricoes(inscricoes);
  renderListaADM();
}

// --- Função para ADM marcar pago ---
function togglePago(index) {
  let inscricoes = carregarInscricoes();
  inscricoes[index].pago = !inscricoes[index].pago;
  salvarInscricoes(inscricoes);
  renderListaADM();
}

// --- Render da lista para ADM ---
function renderListaADM() {
  const lista = document.getElementById("lista-inscricoes");
  if (!lista) return;
  
  const inscricoes = carregarInscricoes();
  lista.innerHTML = "";

  if (inscricoes.length === 0) {
    lista.innerHTML = '<div class="empty">Nenhuma inscrição encontrada.</div>';
    return;
  }

  inscricoes.forEach((inscricao, index) => {
    const card = document.createElement("div");
    card.className = "card";

    let nomeExtra = inscricao.nome === ADM ? ` <span class="adm">(ADM)</span>` : "";

    card.innerHTML = `
      <div class="field"><strong>Nome:</strong> ${inscricao.nome}${nomeExtra}</div>
      <div class="field"><slass="field"><strong>Telefone:</strong> ${inscricao.telefone}</div>
      <div trong>Email:</strong> ${inscricao.email}</div>
      <div cclass="status">
        <label>
          Pago: <input type="checkbox" class="checkbox-pago" ${inscricao.pago ? "checked" : ""} />
        </label>
      </div>
      <div class="actions">
        <button class="btn-excluir">Excluir</button>
      </div>
    `;

    card.querySelector(".btn-excluir").addEventListener("click", () => excluirInscricao(index));
    card.querySelector(".checkbox-pago").addEventListener("change", () => togglePago(index));

    lista.appendChild(card);
  });
}

// --- Pagamento ---
function finalizarPagamento() {
  let inscricoes = carregarInscricoes();
  if (inscricoes.length === 0) {
    alert("Nenhuma inscrição encontrada para pagamento!");
    return;
  }

  // Marca como pago o último inscrito
  let ultimo = inscricoes[inscricoes.length - 1];
  ultimo.pago = true;
  salvarInscricoes(inscricoes);

  // Mostra mensagem na página
  const msg = document.getElementById("mensagem");
  if (msg) msg.textContent = `Pagamento de ${ultimo.nome} registrado com sucesso! ✅`;

  // Atualiza lista na ADM, se estiver aberta
  renderListaADM();
}

// --- Evento do botão de pagamento ---
document.addEventListener("DOMContentLoaded", () => {
  const btn = document.getElementById("pagarBtn");
  if (btn) btn.addEventListener("click", finalizarPagamento);

  // Renderiza lista ADM se estivermos na adm.html
  if (document.getElementById("lista-inscricoes")) renderListaADM();
});
// --- Fim do script França Chess ---\\