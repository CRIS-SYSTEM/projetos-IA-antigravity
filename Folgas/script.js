/**
 * ============================================================================
 * CLASSE: Motor de Cálculo da Escala (Lógica de Negócio - POO)
 * ============================================================================
 */
class ScaleCalculator {
  constructor(startDate, workDays, offDays) {
    this.startDate = this.normalizeDate(startDate);
    this.workDays = workDays;
    this.offDays = offDays;
    this.cycleLength = workDays + offDays;
  }

  normalizeDate(date) {
    const normalized = new Date(date);
    normalized.setHours(0, 0, 0, 0);
    return normalized;
  }

  isOffDay(targetDate) {
    const normalizedTarget = this.normalizeDate(targetDate);
    const timeDiff = normalizedTarget.getTime() - this.startDate.getTime();
    const dayDiff = Math.floor(timeDiff / (1000 * 60 * 60 * 24));
    const positionInCycle = ((dayDiff % this.cycleLength) + this.cycleLength) % this.cycleLength;
    return positionInCycle >= this.workDays;
  }
}

/**
 * ============================================================================
 * CLASSE: Gerenciador de Apresentação (Manipulação do DOM e LocalStorage)
 * ============================================================================
 */
class CalendarApp {
  constructor() {
    // Identificar a página atual para rotear a lógica
    this.isCalendarPage = window.location.pathname.includes('calendario.html');

    if (this.isCalendarPage) {
      this.initCalendarPage();
    } else {
      this.initFormPage();
    }

    if (window.feather) {
      window.feather.replace();
    }
  }

  // ====================================================
  // TELA INICIAL (FORMULÁRIO)
  // ====================================================
  initFormPage() {
    this.form = document.getElementById('schedule-form');
    this.inputName = document.getElementById('input-name');
    this.inputScale = document.getElementById('input-scale');
    this.inputStartDate = document.getElementById('input-start-date');
    this.inputRefMonth = document.getElementById('input-reference-month');
    this.inputNotes = document.getElementById('input-notes');
    
    this.errorContainer = document.getElementById('form-error');
    this.errorMessage = document.getElementById('form-error-message');
    
    this.btnReset = document.getElementById('btn-clear');

    this.form.addEventListener('submit', (e) => this.handleFormSubmit(e));
    this.btnReset.addEventListener('click', () => this.resetForm());
    
    // Tenta preencher com os últimos dados inseridos caso o usuário volte
    this.loadDraft();
  }

  handleFormSubmit(event) {
    event.preventDefault();
    this.hideError();

    const name = this.inputName.value.trim();
    const scaleRaw = this.inputScale.value.trim();
    const startDateVal = this.inputStartDate.value;
    const refMonthVal = this.inputRefMonth.value;
    const notes = this.inputNotes.value.trim();

    if (!name || !scaleRaw || !startDateVal || !refMonthVal) {
      this.showError("Por favor, preencha todos os campos obrigatórios marcados com *.");
      return;
    }

    const parsedScale = this.parseScaleString(scaleRaw);
    if (!parsedScale) {
      this.showError("Formato de escala inválido. Utilize o padrão AxB (ex: 6x1) ou 12x36.");
      return;
    }

    // Salva no localStorage para uso na tela de calendário
    const calendarData = {
      name,
      scaleRaw,
      startDateVal,
      refMonthVal,
      notes
    };
    
    localStorage.setItem('calendarData', JSON.stringify(calendarData));
    
    // Navega para a página de visualização do calendário
    window.location.href = 'calendario.html';
  }

  loadDraft() {
    const draft = localStorage.getItem('calendarData');
    if (draft) {
      const data = JSON.parse(draft);
      this.inputName.value = data.name || '';
      this.inputScale.value = data.scaleRaw || '';
      this.inputStartDate.value = data.startDateVal || '';
      this.inputRefMonth.value = data.refMonthVal || '';
      this.inputNotes.value = data.notes || '';
    }
  }

  resetForm() {
    this.form.reset();
    this.hideError();
    localStorage.removeItem('calendarData');
  }

  showError(msg) {
    this.errorMessage.textContent = msg;
    this.errorContainer.removeAttribute('hidden');
    this.errorContainer.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
  }

  hideError() {
    this.errorContainer.setAttribute('hidden', 'true');
  }

  parseScaleString(scaleStr) {
    const cleaned = scaleStr.trim().toLowerCase();
    if (cleaned === '12x36') return { workDays: 1, offDays: 1 };
    if (cleaned === '24x72') return { workDays: 1, offDays: 3 };

    const regex = /^(\d+)[xX](\d+)$/;
    const match = cleaned.match(regex);

    if (match) {
      const workDays = parseInt(match[1], 10);
      const offDays = parseInt(match[2], 10);
      if (workDays > 0 && offDays > 0) return { workDays, offDays };
    }
    return null;
  }

  // ====================================================
  // TELA DE CALENDÁRIO (RESULTADOS)
  // ====================================================
  initCalendarPage() {
    this.calEmployeeName = document.getElementById('cal-employee-name');
    this.calScale = document.getElementById('cal-scale');
    this.calCycleStart = document.getElementById('cal-cycle-start');
    this.calMonthTitle = document.getElementById('cal-month-title');
    this.calNotes = document.getElementById('cal-notes');
    this.notesBlock = document.getElementById('notes-block');
    this.generationDateSpan = document.getElementById('generation-date');
    
    this.weekdaysContainer = document.getElementById('calendar-weekdays');
    this.daysContainer = document.getElementById('calendar-days');
    
    this.statWork = document.getElementById('stat-work-days');
    this.statOff = document.getElementById('stat-off-days');
    this.statTotal = document.getElementById('stat-total-days');

    this.btnPrint = document.getElementById('btn-print');
    this.btnBack = document.getElementById('btn-back');

    this.btnPrint.addEventListener('click', () => window.print());
    this.btnBack.addEventListener('click', () => {
      // Retorna à tela inicial
      window.location.href = 'index.html';
    });

    // Inicia a renderização caso existam dados válidos no storage
    this.loadAndRenderFromStorage();
  }

  loadAndRenderFromStorage() {
    const dataStr = localStorage.getItem('calendarData');
    if (!dataStr) {
      alert("Nenhum dado encontrado. Redirecionando para a tela inicial.");
      window.location.href = 'index.html';
      return;
    }

    const data = JSON.parse(dataStr);
    const parsedScale = this.parseScaleString(data.scaleRaw);
    
    if (!parsedScale) {
       window.location.href = 'index.html';
       return;
    }

    const startDate = new Date(data.startDateVal + 'T00:00:00');
    const [year, month] = data.refMonthVal.split('-').map(Number);
    const referenceMonthDate = new Date(year, month - 1, 1);

    const calculator = new ScaleCalculator(startDate, parsedScale.workDays, parsedScale.offDays);

    this.renderCalendar(data.name, data.scaleRaw, startDate, referenceMonthDate, calculator, data.notes);
  }

  renderCalendar(name, scaleText, startDate, referenceMonth, calculator, notes) {
    this.calEmployeeName.textContent = name;
    this.calScale.textContent = scaleText.toUpperCase();
    this.calCycleStart.textContent = startDate.toLocaleDateString('pt-BR');

    const monthFormatter = new Intl.DateTimeFormat('pt-BR', { month: 'long', year: 'numeric' });
    this.calMonthTitle.textContent = monthFormatter.format(referenceMonth);

    if (notes) {
      this.calNotes.textContent = notes;
      this.notesBlock.removeAttribute('hidden');
    } else {
      this.notesBlock.setAttribute('hidden', 'true');
    }

    const now = new Date();
    this.generationDateSpan.textContent = now.toLocaleDateString('pt-BR') + ' às ' + now.toLocaleTimeString('pt-BR', { hour: '2-digit', minute: '2-digit' });

    this.weekdaysContainer.innerHTML = '';
    this.daysContainer.innerHTML = '';

    const weekdaysNames = ['Dom', 'Seg', 'Ter', 'Qua', 'Qui', 'Sex', 'Sáb'];
    weekdaysNames.forEach(dayName => {
      const weekdayEl = document.createElement('div');
      weekdayEl.className = 'calendar-weekday';
      weekdayEl.textContent = dayName;
      weekdayEl.setAttribute('role', 'columnheader');
      this.weekdaysContainer.appendChild(weekdayEl);
    });

    const year = referenceMonth.getFullYear();
    const month = referenceMonth.getMonth();
    const firstDayIndex = new Date(year, month, 1).getDay();
    const totalDaysInMonth = new Date(year, month + 1, 0).getDate();

    let countWork = 0;
    let countOff = 0;

    const today = new Date();
    today.setHours(0, 0, 0, 0);

    // Preenche espaços em branco do início do mês
    for (let i = 0; i < firstDayIndex; i++) {
      const emptyCell = document.createElement('div');
      emptyCell.className = 'calendar-day calendar-day--empty';
      this.daysContainer.appendChild(emptyCell);
    }

    // Renderiza cada dia
    for (let day = 1; day <= totalDaysInMonth; day++) {
      const currentDate = new Date(year, month, day);
      const isOff = calculator.isOffDay(currentDate);
      const isSunday = currentDate.getDay() === 0;

      const dayCell = document.createElement('div');
      dayCell.className = 'calendar-day';
      dayCell.setAttribute('role', 'gridcell');

      const numberEl = document.createElement('span');
      numberEl.className = 'calendar-day-number';
      numberEl.textContent = day;

      const badgeEl = document.createElement('span');
      badgeEl.className = 'calendar-day-badge';

      // Define se é folga ou trabalho
      if (isOff) {
        dayCell.classList.add('calendar-day--off');
        badgeEl.textContent = 'Folga';
        countOff++;
      } else {
        dayCell.classList.add('calendar-day--work');
        badgeEl.textContent = 'Trabalho';
        countWork++;
      }

      // Adiciona estilo prioritário para domingos
      if (isSunday) {
        dayCell.classList.add('calendar-day--sunday');
      }

      // Destaque para hoje
      if (currentDate.getTime() === today.getTime()) {
        dayCell.classList.add('calendar-day--today');
      }

      dayCell.appendChild(numberEl);
      dayCell.appendChild(badgeEl);
      this.daysContainer.appendChild(dayCell);
    }

    this.statWork.textContent = countWork;
    this.statOff.textContent = countOff;
    this.statTotal.textContent = totalDaysInMonth;
    
    if (window.feather) {
      window.feather.replace();
    }
  }
}

document.addEventListener('DOMContentLoaded', () => {
  window.app = new CalendarApp();
});
