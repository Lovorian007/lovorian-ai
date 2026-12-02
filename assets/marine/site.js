const menu = document.querySelector('.menu-toggle');
if (menu) {
  const navigation = document.getElementById(menu.getAttribute('aria-controls'));
  menu.addEventListener('click', () => {
    const open = navigation.classList.toggle('open');
    menu.setAttribute('aria-expanded', String(open));
  });
  document.documentElement.classList.add('enhanced');
}

const explorer = document.querySelector('[data-demo]');
if (explorer) {
  const stages = Array.from(explorer.querySelectorAll('.step'));
  const trails = {
    room: 'Vessel overview',
    engine: 'Engine room',
    record: 'Engine room / Port engine',
    evidence: 'Port engine / Supporting evidence'
  };
  const questions = [...document.querySelectorAll('[data-question]')];
  const answers = [...document.querySelectorAll('.answer')];
  const back = explorer.querySelector('.return-question');
  let selectedQuestion;
  function selectQuestion(index, focus) {
    selectedQuestion = questions[index];
    questions.forEach((question, i) => {
      question.setAttribute('aria-current', String(i === index));
      answers[i].hidden = i !== index;
    });
    if (focus) answers[index].focus();
  }
  questions.forEach((question, index) => question.addEventListener('click', event => {
    event.preventDefault();
    selectQuestion(index, true);
  }));
  const linkedQuestion = answers.findIndex(answer => '#' + answer.id === location.hash);
  selectQuestion(Math.max(0, linkedQuestion), false);
  back.addEventListener('click', () => {
    selectedQuestion.focus();
    selectedQuestion.scrollIntoView({block: 'center'});
  });
  function showStage(id, moveFocus) {
    const current = stages.find(stage => stage.id === id);
    if (!current) return;
    for (const stage of stages) stage.hidden = stage !== current;
    for (const control of explorer.querySelectorAll('.selectors button, .zone')) {
      const selected = control.dataset.show === id || (id === 'evidence' && control.dataset.show === 'record');
      control.setAttribute('aria-pressed', String(selected));
    }
    explorer.querySelector('.crumb').textContent = 'Boat Book / ' + trails[id];
    explorer.dataset.stage = id;
    if (moveFocus) {
      current.focus({preventScroll: true});
      const heading = current.querySelector('h2');
      const bounds = heading.getBoundingClientRect();
      if (bounds.top < 24 || bounds.bottom > innerHeight / 2) {
        heading.scrollIntoView({block: 'start'});
      }
    }
  }
  document.addEventListener('click', event => {
    const control = event.target.closest('[data-show]');
    if (!control) return;
    event.preventDefault();
    if (control.closest('.answer')) back.hidden = false;
    else if (!control.closest('.step')) back.hidden = true;
    showStage(control.dataset.show, true);
  });
  showStage(Object.hasOwn(trails, location.hash.slice(1)) ? location.hash.slice(1) : 'room', false);
}
const sequence = document.querySelector('.sequence');
if (sequence) {
  const replay = document.querySelector('[data-replay]');
  function play() {
    sequence.classList.remove('play');
    void sequence.offsetWidth;
    sequence.classList.add('play');
  }
  if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
    replay.hidden = false;
    replay.addEventListener('click', play);
    if ('IntersectionObserver' in window) {
      const observer = new IntersectionObserver(entries => {
        if (entries.some(entry => entry.isIntersecting)) { play(); observer.disconnect(); }
      });
      observer.observe(sequence);
    }
  }
}
const inquiry = document.querySelector('.form');
if (inquiry) {
  const message = document.getElementById('form-error');
  inquiry.addEventListener('invalid', () => {
    const field = inquiry.querySelector(':invalid');
    if (field) message.textContent = field.labels[0].textContent + ' — ' + field.validationMessage;
  }, true);
  inquiry.addEventListener('input', () => { message.textContent = ''; });
}
