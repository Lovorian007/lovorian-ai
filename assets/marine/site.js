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
    history.pushState({question:index}, '', question.hash);
    selectQuestion(index, true);
  }));
  const linkedQuestion = answers.findIndex(answer => '#' + answer.id === location.hash);
  selectQuestion(Math.max(0, linkedQuestion), false);
  back.addEventListener('click', () => {
    history.pushState({question:questions.indexOf(selectedQuestion)}, '', selectedQuestion.hash);
    selectedQuestion.focus();
    selectedQuestion.scrollIntoView({block: 'center'});
  });
  function showStage(id, moveFocus) {
    const current = stages.find(stage => stage.id === id);
    if (!current) return;
    for (const stage of stages) stage.hidden = stage !== current;
    for (const control of explorer.querySelectorAll('.selectors [data-show], .zone')) {
      const selected = (control.classList.contains('zone') && id !== 'room') || control.dataset.show === id || (id === 'evidence' && control.dataset.show === 'record');
      control.setAttribute('aria-current', selected ? 'location' : 'false');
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
    const question = back.hidden ? null : questions.indexOf(selectedQuestion);
    const hash = '#' + control.dataset.show;
    if (location.hash !== hash) history.pushState({question}, '', hash);
    showStage(control.dataset.show, true);
  });
  function restore(focus) {
    const id = location.hash.slice(1);
    const answerIndex = answers.findIndex(answer => answer.id === id);
    const question = history.state?.question;
    back.hidden = !Number.isInteger(question) || !Object.hasOwn(trails, id);
    selectQuestion(answerIndex >= 0 ? answerIndex : questions[question] ? question : 0, false);
    showStage(Object.hasOwn(trails, id) ? id : 'room', focus && Object.hasOwn(trails, id));
    if (focus && answerIndex >= 0) selectedQuestion.focus();
  }
  window.addEventListener('popstate', () => restore(true));
  restore(false);
}
const sequence = document.querySelector('.records');
const motionPreference = window.matchMedia('(prefers-reduced-motion: reduce)');
if (sequence && 'IntersectionObserver' in window) {
  const playback = sequence.querySelector('[data-playback]');
  let visible = false;
  let pausedByVisitor = false;
  function updatePlayback() {
    const animate = !motionPreference.matches;
    playback.hidden = !animate;
    playback.textContent = pausedByVisitor ? 'Resume assembly' : 'Pause assembly';
    if (visible && animate) sequence.classList.add('cycling');
    sequence.classList.toggle('running', animate && visible && !document.hidden && !pausedByVisitor);
  }
  const visibility = new IntersectionObserver(([entry]) => {
    visible = entry.isIntersecting;
    updatePlayback();
  });
  visibility.observe(sequence.querySelector('.assembly-stage'));
  playback.addEventListener('click', () => {
    pausedByVisitor = !pausedByVisitor;
    updatePlayback();
  });
  motionPreference.addEventListener('change', updatePlayback);
  document.addEventListener('visibilitychange', updatePlayback);
}

if ('IntersectionObserver' in window) {
  const reveals = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      entry.target.classList.add('in-view');
      reveals.unobserve(entry.target);
    }
  }, {threshold: 0.12});
  document.querySelectorAll('[data-reveal], [data-divider]').forEach(item => reveals.observe(item));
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

// The original exterior photograph uses three independently selectable location cards.
const locationButtons = [...document.querySelectorAll('[data-spot]')];
for (const marker of locationButtons) {
  marker.hidden = false;
  marker.addEventListener('click', () => {
    const expand = marker.getAttribute('aria-expanded') !== 'true';
    for (const other of locationButtons) {
      const selected = expand && other === marker;
      other.setAttribute('aria-expanded', String(selected));
      document.getElementById(other.dataset.spot).hidden = !selected;
    }
  });
}
