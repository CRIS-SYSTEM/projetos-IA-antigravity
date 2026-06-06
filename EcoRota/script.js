// Aguarda o carregamento completo do DOM para iniciar os scripts
document.addEventListener("DOMContentLoaded", () => {
  
  // ==========================================
  // ELEMENTOS DO DOM
  // ==========================================
  const header = document.getElementById("header");
  const menuBtn = document.getElementById("menuBtn");
  const mobileMenu = document.getElementById("mobileMenu");
  const formColeta = document.getElementById("formColeta");
  const modal = document.getElementById("modal");
  const modalContent = document.getElementById("modalContent");
  const btnFechar = document.getElementById("btnFechar");
  const codigoProtocolo = document.getElementById("codigoProtocolo");
  const dataInput = document.getElementById("data");

  // ==========================================
  // CONFIGURAÇÃO DA DATA MÍNIMA (Hoje)
  // ==========================================
  // Evita que o usuário agende uma coleta para datas passadas
  const hoje = new Date();
  const yyyy = hoje.getFullYear();
  const mm = String(hoje.getMonth() + 1).padStart(2, '0');
  const dd = String(hoje.getDate()).padStart(2, '0');
  dataInput.min = `${yyyy}-${mm}-${dd}`;

  // ==========================================
  // COMPORTAMENTO DO CABEÇALHO (Scroll)
  // ==========================================
  // Adiciona sombra e altera opacidade do menu ao rolar a página
  window.addEventListener("scroll", () => {
    if (window.scrollY > 50) {
      header.classList.add("shadow-md", "bg-white/95");
      header.classList.remove("shadow-sm", "bg-white/80");
    } else {
      header.classList.add("shadow-sm", "bg-white/80");
      header.classList.remove("shadow-md", "bg-white/95");
    }
  });

  // ==========================================
  // MENU MOBILE (Responsivo)
  // ==========================================
  // Alterna a visibilidade do menu de navegação em telas pequenas
  menuBtn.addEventListener("click", () => {
    mobileMenu.classList.toggle("hidden");
  });

  // Fecha o menu móvel automaticamente ao clicar em qualquer link interno
  const mobileLinks = mobileMenu.querySelectorAll("a");
  mobileLinks.forEach(link => {
    link.addEventListener("click", () => {
      mobileMenu.classList.add("hidden");
    });
  });

  // ==========================================
  // LOGICA E VALIDAÇÃO DO FORMULÁRIO
  // ==========================================
  formColeta.addEventListener("submit", (e) => {
    e.preventDefault(); // Impede o recarregamento padrão da página

    // Captura os checkboxes selecionados do tipo de lixo eletrônico
    const checkboxes = document.querySelectorAll('input[name="tipoLixo"]:checked');
    
    // Validação personalizada para garantir que pelo menos um tipo de lixo foi escolhido
    if (checkboxes.length === 0) {
      alert("Por favor, selecione pelo menos uma opção de tipo de lixo eletrônico.");
      return;
    }

    // Executa a validação nativa dos campos obrigatórios do HTML5
    if (!formColeta.checkValidity()) {
      formColeta.reportValidity(); // Mostra balões de erro nativos caso falhe
      return;
    }

    // Se passou na validação, gera o protocolo e abre o modal de sucesso
    const protocoloGerado = gerarProtocolo();
    codigoProtocolo.textContent = protocoloGerado;
    
    exibirModal();
  });

  // ==========================================
  // GERADOR DE PROTOCOLO ALEATÓRIO
  // ==========================================
  // Cria um código único com formato ECR-XXXXXX para fins de demonstração
  function gerarProtocolo() {
    const numeroAleatorio = Math.floor(100000 + Math.random() * 900000);
    return `ECR-${numeroAleatorio}`;
  }

  // ==========================================
  // CONTROLE DO MODAL DE FEEDBACK VISUAL
  // ==========================================
  function exibirModal() {
    modal.classList.remove("hidden");
    modal.classList.add("flex");
    
    // Pequeno atraso para permitir transição visual suave de escala e opacidade
    setTimeout(() => {
      modalContent.classList.remove("scale-95", "opacity-0");
      modalContent.classList.add("scale-100", "opacity-100");
    }, 50);
  }

  function fecharModal() {
    modalContent.classList.remove("scale-100", "opacity-100");
    modalContent.classList.add("scale-95", "opacity-0");
    
    // Aguarda o término da transição CSS antes de ocultar o container do modal
    setTimeout(() => {
      modal.classList.add("hidden");
      modal.classList.remove("flex");
      formColeta.reset(); // Reseta os campos do formulário para o estado inicial
    }, 300);
  }

  // Eventos para fechar o modal
  btnFechar.addEventListener("click", fecharModal);
  
  // Fecha o modal caso o usuário clique na área escura externa
  modal.addEventListener("click", (e) => {
    if (e.target === modal) {
      fecharModal();
    }
  });
});
