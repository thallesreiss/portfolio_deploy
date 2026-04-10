# Code Citations

## License: unknown
https://github.com/albertopiffer/proj-html-vuejs/blob/63d59d8cfc85292ac8684ce0cbbb3732b51aa8a4/src/components/mainComponents/mainSection1.vue

```
Aqui estão **exemplos de frontend moderno** que você pode implementar no seu portfólio:

## 1. **Alternador de Tema (Light/Dark)**
Toggle botão no header para alternar entre tema claro e escuro usando CSS variables e localStorage.

```html
<button class="theme-toggle" id="themeToggle" aria-label="Alternar tema">🌙</button>
```

```javascript
// JavaScript
const toggle = document.getElementById('themeToggle');
const html = document.documentElement;
const savedTheme = localStorage.getItem('theme') || 'dark';

html.dataset.theme = savedTheme;
toggle.textContent = savedTheme === 'dark' ? '☀️' : '🌙';

toggle.addEventListener('click', () => {
  const newTheme = html.dataset.theme === 'dark' ? 'light' : 'dark';
  html.dataset.theme = newTheme;
  localStorage.setItem('theme', newTheme);
  toggle.textContent = newTheme === 'dark' ? '☀️' : '🌙';
});
```

---

## 2. **Filtro de Projetos por Categoria/Tecnologia**
Cards interativos que filtram projetos em tempo real.

```html
<div class="filter-tags">
  <button class="filter-btn active" data-filter="all">Todos</button>
  <button class="filter-btn" data-filter="Web App">Web App</button>
  <button class="filter-btn" data-filter="Chatbot">Chatbot</button>
  <button class="filter-btn" data-filter="Aplicativo">Aplicativo</button>
</div>

<div class="projects-grid" id="projectsGrid">
  <!-- projetos com data-category -->
</div>
```

```javascript
document.querySelectorAll('.filter-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    const filter = btn.dataset.filter;
    document.querySelectorAll('.project-card').forEach(card => {
      card.style.display = 
        filter === 'all' || card.dataset.category === filter ? 'flex' : 'none';
    });
  });
});
```

---

## 3. **Animação ao Scroll (Fade-In)**
Cards e elementos aparecem com animação conforme o usuário rola.

```css
.fade-in {
  opacity: 0;
  transform: translateY(30px);
  animation: fadeInUp 0.6s ease-out forwards;
}

@keyframes fadeInUp {
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
```

```javascript
const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.classList.add('fade-in');
      observer.unobserve(entry.target);
    }
  });
});

document.querySelectorAll('.project-card, .skill
```


## License: unknown
https://github.com/albertopiffer/proj-html-vuejs/blob/63d59d8cfc85292ac8684ce0cbbb3732b51aa8a4/src/components/mainComponents/mainSection1.vue

```
Aqui estão **exemplos de frontend moderno** que você pode implementar no seu portfólio:

## 1. **Alternador de Tema (Light/Dark)**
Toggle botão no header para alternar entre tema claro e escuro usando CSS variables e localStorage.

```html
<button class="theme-toggle" id="themeToggle" aria-label="Alternar tema">🌙</button>
```

```javascript
// JavaScript
const toggle = document.getElementById('themeToggle');
const html = document.documentElement;
const savedTheme = localStorage.getItem('theme') || 'dark';

html.dataset.theme = savedTheme;
toggle.textContent = savedTheme === 'dark' ? '☀️' : '🌙';

toggle.addEventListener('click', () => {
  const newTheme = html.dataset.theme === 'dark' ? 'light' : 'dark';
  html.dataset.theme = newTheme;
  localStorage.setItem('theme', newTheme);
  toggle.textContent = newTheme === 'dark' ? '☀️' : '🌙';
});
```

---

## 2. **Filtro de Projetos por Categoria/Tecnologia**
Cards interativos que filtram projetos em tempo real.

```html
<div class="filter-tags">
  <button class="filter-btn active" data-filter="all">Todos</button>
  <button class="filter-btn" data-filter="Web App">Web App</button>
  <button class="filter-btn" data-filter="Chatbot">Chatbot</button>
  <button class="filter-btn" data-filter="Aplicativo">Aplicativo</button>
</div>

<div class="projects-grid" id="projectsGrid">
  <!-- projetos com data-category -->
</div>
```

```javascript
document.querySelectorAll('.filter-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    const filter = btn.dataset.filter;
    document.querySelectorAll('.project-card').forEach(card => {
      card.style.display = 
        filter === 'all' || card.dataset.category === filter ? 'flex' : 'none';
    });
  });
});
```

---

## 3. **Animação ao Scroll (Fade-In)**
Cards e elementos aparecem com animação conforme o usuário rola.

```css
.fade-in {
  opacity: 0;
  transform: translateY(30px);
  animation: fadeInUp 0.6s ease-out forwards;
}

@keyframes fadeInUp {
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
```

```javascript
const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.classList.add('fade-in');
      observer.unobserve(entry.target);
    }
  });
});

document.querySelectorAll('.project-card, .skill
```


## License: unknown
https://github.com/albertopiffer/proj-html-vuejs/blob/63d59d8cfc85292ac8684ce0cbbb3732b51aa8a4/src/components/mainComponents/mainSection1.vue

```
Aqui estão **exemplos de frontend moderno** que você pode implementar no seu portfólio:

## 1. **Alternador de Tema (Light/Dark)**
Toggle botão no header para alternar entre tema claro e escuro usando CSS variables e localStorage.

```html
<button class="theme-toggle" id="themeToggle" aria-label="Alternar tema">🌙</button>
```

```javascript
// JavaScript
const toggle = document.getElementById('themeToggle');
const html = document.documentElement;
const savedTheme = localStorage.getItem('theme') || 'dark';

html.dataset.theme = savedTheme;
toggle.textContent = savedTheme === 'dark' ? '☀️' : '🌙';

toggle.addEventListener('click', () => {
  const newTheme = html.dataset.theme === 'dark' ? 'light' : 'dark';
  html.dataset.theme = newTheme;
  localStorage.setItem('theme', newTheme);
  toggle.textContent = newTheme === 'dark' ? '☀️' : '🌙';
});
```

---

## 2. **Filtro de Projetos por Categoria/Tecnologia**
Cards interativos que filtram projetos em tempo real.

```html
<div class="filter-tags">
  <button class="filter-btn active" data-filter="all">Todos</button>
  <button class="filter-btn" data-filter="Web App">Web App</button>
  <button class="filter-btn" data-filter="Chatbot">Chatbot</button>
  <button class="filter-btn" data-filter="Aplicativo">Aplicativo</button>
</div>

<div class="projects-grid" id="projectsGrid">
  <!-- projetos com data-category -->
</div>
```

```javascript
document.querySelectorAll('.filter-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    const filter = btn.dataset.filter;
    document.querySelectorAll('.project-card').forEach(card => {
      card.style.display = 
        filter === 'all' || card.dataset.category === filter ? 'flex' : 'none';
    });
  });
});
```

---

## 3. **Animação ao Scroll (Fade-In)**
Cards e elementos aparecem com animação conforme o usuário rola.

```css
.fade-in {
  opacity: 0;
  transform: translateY(30px);
  animation: fadeInUp 0.6s ease-out forwards;
}

@keyframes fadeInUp {
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
```

```javascript
const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.classList.add('fade-in');
      observer.unobserve(entry.target);
    }
  });
});

document.querySelectorAll('.project-card, .skill
```


## License: unknown
https://github.com/albertopiffer/proj-html-vuejs/blob/63d59d8cfc85292ac8684ce0cbbb3732b51aa8a4/src/components/mainComponents/mainSection1.vue

```
Aqui estão **exemplos de frontend moderno** que você pode implementar no seu portfólio:

## 1. **Alternador de Tema (Light/Dark)**
Toggle botão no header para alternar entre tema claro e escuro usando CSS variables e localStorage.

```html
<button class="theme-toggle" id="themeToggle" aria-label="Alternar tema">🌙</button>
```

```javascript
// JavaScript
const toggle = document.getElementById('themeToggle');
const html = document.documentElement;
const savedTheme = localStorage.getItem('theme') || 'dark';

html.dataset.theme = savedTheme;
toggle.textContent = savedTheme === 'dark' ? '☀️' : '🌙';

toggle.addEventListener('click', () => {
  const newTheme = html.dataset.theme === 'dark' ? 'light' : 'dark';
  html.dataset.theme = newTheme;
  localStorage.setItem('theme', newTheme);
  toggle.textContent = newTheme === 'dark' ? '☀️' : '🌙';
});
```

---

## 2. **Filtro de Projetos por Categoria/Tecnologia**
Cards interativos que filtram projetos em tempo real.

```html
<div class="filter-tags">
  <button class="filter-btn active" data-filter="all">Todos</button>
  <button class="filter-btn" data-filter="Web App">Web App</button>
  <button class="filter-btn" data-filter="Chatbot">Chatbot</button>
  <button class="filter-btn" data-filter="Aplicativo">Aplicativo</button>
</div>

<div class="projects-grid" id="projectsGrid">
  <!-- projetos com data-category -->
</div>
```

```javascript
document.querySelectorAll('.filter-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    const filter = btn.dataset.filter;
    document.querySelectorAll('.project-card').forEach(card => {
      card.style.display = 
        filter === 'all' || card.dataset.category === filter ? 'flex' : 'none';
    });
  });
});
```

---

## 3. **Animação ao Scroll (Fade-In)**
Cards e elementos aparecem com animação conforme o usuário rola.

```css
.fade-in {
  opacity: 0;
  transform: translateY(30px);
  animation: fadeInUp 0.6s ease-out forwards;
}

@keyframes fadeInUp {
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
```

```javascript
const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.classList.add('fade-in');
      observer.unobserve(entry.target);
    }
  });
});

document.querySelectorAll('.project-card, .skill
```


## License: unknown
https://github.com/albertopiffer/proj-html-vuejs/blob/63d59d8cfc85292ac8684ce0cbbb3732b51aa8a4/src/components/mainComponents/mainSection1.vue

```
Aqui estão **exemplos de frontend moderno** que você pode implementar no seu portfólio:

## 1. **Alternador de Tema (Light/Dark)**
Toggle botão no header para alternar entre tema claro e escuro usando CSS variables e localStorage.

```html
<button class="theme-toggle" id="themeToggle" aria-label="Alternar tema">🌙</button>
```

```javascript
// JavaScript
const toggle = document.getElementById('themeToggle');
const html = document.documentElement;
const savedTheme = localStorage.getItem('theme') || 'dark';

html.dataset.theme = savedTheme;
toggle.textContent = savedTheme === 'dark' ? '☀️' : '🌙';

toggle.addEventListener('click', () => {
  const newTheme = html.dataset.theme === 'dark' ? 'light' : 'dark';
  html.dataset.theme = newTheme;
  localStorage.setItem('theme', newTheme);
  toggle.textContent = newTheme === 'dark' ? '☀️' : '🌙';
});
```

---

## 2. **Filtro de Projetos por Categoria/Tecnologia**
Cards interativos que filtram projetos em tempo real.

```html
<div class="filter-tags">
  <button class="filter-btn active" data-filter="all">Todos</button>
  <button class="filter-btn" data-filter="Web App">Web App</button>
  <button class="filter-btn" data-filter="Chatbot">Chatbot</button>
  <button class="filter-btn" data-filter="Aplicativo">Aplicativo</button>
</div>

<div class="projects-grid" id="projectsGrid">
  <!-- projetos com data-category -->
</div>
```

```javascript
document.querySelectorAll('.filter-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    const filter = btn.dataset.filter;
    document.querySelectorAll('.project-card').forEach(card => {
      card.style.display = 
        filter === 'all' || card.dataset.category === filter ? 'flex' : 'none';
    });
  });
});
```

---

## 3. **Animação ao Scroll (Fade-In)**
Cards e elementos aparecem com animação conforme o usuário rola.

```css
.fade-in {
  opacity: 0;
  transform: translateY(30px);
  animation: fadeInUp 0.6s ease-out forwards;
}

@keyframes fadeInUp {
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
```

```javascript
const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.classList.add('fade-in');
      observer.unobserve(entry.target);
    }
  });
});

document.querySelectorAll('.project-card, .skill
```


## License: unknown
https://github.com/albertopiffer/proj-html-vuejs/blob/63d59d8cfc85292ac8684ce0cbbb3732b51aa8a4/src/components/mainComponents/mainSection1.vue

```
Aqui estão **exemplos de frontend moderno** que você pode implementar no seu portfólio:

## 1. **Alternador de Tema (Light/Dark)**
Toggle botão no header para alternar entre tema claro e escuro usando CSS variables e localStorage.

```html
<button class="theme-toggle" id="themeToggle" aria-label="Alternar tema">🌙</button>
```

```javascript
// JavaScript
const toggle = document.getElementById('themeToggle');
const html = document.documentElement;
const savedTheme = localStorage.getItem('theme') || 'dark';

html.dataset.theme = savedTheme;
toggle.textContent = savedTheme === 'dark' ? '☀️' : '🌙';

toggle.addEventListener('click', () => {
  const newTheme = html.dataset.theme === 'dark' ? 'light' : 'dark';
  html.dataset.theme = newTheme;
  localStorage.setItem('theme', newTheme);
  toggle.textContent = newTheme === 'dark' ? '☀️' : '🌙';
});
```

---

## 2. **Filtro de Projetos por Categoria/Tecnologia**
Cards interativos que filtram projetos em tempo real.

```html
<div class="filter-tags">
  <button class="filter-btn active" data-filter="all">Todos</button>
  <button class="filter-btn" data-filter="Web App">Web App</button>
  <button class="filter-btn" data-filter="Chatbot">Chatbot</button>
  <button class="filter-btn" data-filter="Aplicativo">Aplicativo</button>
</div>

<div class="projects-grid" id="projectsGrid">
  <!-- projetos com data-category -->
</div>
```

```javascript
document.querySelectorAll('.filter-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    const filter = btn.dataset.filter;
    document.querySelectorAll('.project-card').forEach(card => {
      card.style.display = 
        filter === 'all' || card.dataset.category === filter ? 'flex' : 'none';
    });
  });
});
```

---

## 3. **Animação ao Scroll (Fade-In)**
Cards e elementos aparecem com animação conforme o usuário rola.

```css
.fade-in {
  opacity: 0;
  transform: translateY(30px);
  animation: fadeInUp 0.6s ease-out forwards;
}

@keyframes fadeInUp {
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
```

```javascript
const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.classList.add('fade-in');
      observer.unobserve(entry.target);
    }
  });
});

document.querySelectorAll('.project-card, .skill
```


## License: unknown
https://github.com/albertopiffer/proj-html-vuejs/blob/63d59d8cfc85292ac8684ce0cbbb3732b51aa8a4/src/components/mainComponents/mainSection1.vue

```
Aqui estão **exemplos de frontend moderno** que você pode implementar no seu portfólio:

## 1. **Alternador de Tema (Light/Dark)**
Toggle botão no header para alternar entre tema claro e escuro usando CSS variables e localStorage.

```html
<button class="theme-toggle" id="themeToggle" aria-label="Alternar tema">🌙</button>
```

```javascript
// JavaScript
const toggle = document.getElementById('themeToggle');
const html = document.documentElement;
const savedTheme = localStorage.getItem('theme') || 'dark';

html.dataset.theme = savedTheme;
toggle.textContent = savedTheme === 'dark' ? '☀️' : '🌙';

toggle.addEventListener('click', () => {
  const newTheme = html.dataset.theme === 'dark' ? 'light' : 'dark';
  html.dataset.theme = newTheme;
  localStorage.setItem('theme', newTheme);
  toggle.textContent = newTheme === 'dark' ? '☀️' : '🌙';
});
```

---

## 2. **Filtro de Projetos por Categoria/Tecnologia**
Cards interativos que filtram projetos em tempo real.

```html
<div class="filter-tags">
  <button class="filter-btn active" data-filter="all">Todos</button>
  <button class="filter-btn" data-filter="Web App">Web App</button>
  <button class="filter-btn" data-filter="Chatbot">Chatbot</button>
  <button class="filter-btn" data-filter="Aplicativo">Aplicativo</button>
</div>

<div class="projects-grid" id="projectsGrid">
  <!-- projetos com data-category -->
</div>
```

```javascript
document.querySelectorAll('.filter-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    const filter = btn.dataset.filter;
    document.querySelectorAll('.project-card').forEach(card => {
      card.style.display = 
        filter === 'all' || card.dataset.category === filter ? 'flex' : 'none';
    });
  });
});
```

---

## 3. **Animação ao Scroll (Fade-In)**
Cards e elementos aparecem com animação conforme o usuário rola.

```css
.fade-in {
  opacity: 0;
  transform: translateY(30px);
  animation: fadeInUp 0.6s ease-out forwards;
}

@keyframes fadeInUp {
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
```

```javascript
const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.classList.add('fade-in');
      observer.unobserve(entry.target);
    }
  });
});

document.querySelectorAll('.project-card, .skill
```


## License: unknown
https://github.com/albertopiffer/proj-html-vuejs/blob/63d59d8cfc85292ac8684ce0cbbb3732b51aa8a4/src/components/mainComponents/mainSection1.vue

```
Aqui estão **exemplos de frontend moderno** que você pode implementar no seu portfólio:

## 1. **Alternador de Tema (Light/Dark)**
Toggle botão no header para alternar entre tema claro e escuro usando CSS variables e localStorage.

```html
<button class="theme-toggle" id="themeToggle" aria-label="Alternar tema">🌙</button>
```

```javascript
// JavaScript
const toggle = document.getElementById('themeToggle');
const html = document.documentElement;
const savedTheme = localStorage.getItem('theme') || 'dark';

html.dataset.theme = savedTheme;
toggle.textContent = savedTheme === 'dark' ? '☀️' : '🌙';

toggle.addEventListener('click', () => {
  const newTheme = html.dataset.theme === 'dark' ? 'light' : 'dark';
  html.dataset.theme = newTheme;
  localStorage.setItem('theme', newTheme);
  toggle.textContent = newTheme === 'dark' ? '☀️' : '🌙';
});
```

---

## 2. **Filtro de Projetos por Categoria/Tecnologia**
Cards interativos que filtram projetos em tempo real.

```html
<div class="filter-tags">
  <button class="filter-btn active" data-filter="all">Todos</button>
  <button class="filter-btn" data-filter="Web App">Web App</button>
  <button class="filter-btn" data-filter="Chatbot">Chatbot</button>
  <button class="filter-btn" data-filter="Aplicativo">Aplicativo</button>
</div>

<div class="projects-grid" id="projectsGrid">
  <!-- projetos com data-category -->
</div>
```

```javascript
document.querySelectorAll('.filter-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    const filter = btn.dataset.filter;
    document.querySelectorAll('.project-card').forEach(card => {
      card.style.display = 
        filter === 'all' || card.dataset.category === filter ? 'flex' : 'none';
    });
  });
});
```

---

## 3. **Animação ao Scroll (Fade-In)**
Cards e elementos aparecem com animação conforme o usuário rola.

```css
.fade-in {
  opacity: 0;
  transform: translateY(30px);
  animation: fadeInUp 0.6s ease-out forwards;
}

@keyframes fadeInUp {
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
```

```javascript
const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.classList.add('fade-in');
      observer.unobserve(entry.target);
    }
  });
});

document.querySelectorAll('.project-card, .skill
```


## License: unknown
https://github.com/albertopiffer/proj-html-vuejs/blob/63d59d8cfc85292ac8684ce0cbbb3732b51aa8a4/src/components/mainComponents/mainSection1.vue

```
Aqui estão **exemplos de frontend moderno** que você pode implementar no seu portfólio:

## 1. **Alternador de Tema (Light/Dark)**
Toggle botão no header para alternar entre tema claro e escuro usando CSS variables e localStorage.

```html
<button class="theme-toggle" id="themeToggle" aria-label="Alternar tema">🌙</button>
```

```javascript
// JavaScript
const toggle = document.getElementById('themeToggle');
const html = document.documentElement;
const savedTheme = localStorage.getItem('theme') || 'dark';

html.dataset.theme = savedTheme;
toggle.textContent = savedTheme === 'dark' ? '☀️' : '🌙';

toggle.addEventListener('click', () => {
  const newTheme = html.dataset.theme === 'dark' ? 'light' : 'dark';
  html.dataset.theme = newTheme;
  localStorage.setItem('theme', newTheme);
  toggle.textContent = newTheme === 'dark' ? '☀️' : '🌙';
});
```

---

## 2. **Filtro de Projetos por Categoria/Tecnologia**
Cards interativos que filtram projetos em tempo real.

```html
<div class="filter-tags">
  <button class="filter-btn active" data-filter="all">Todos</button>
  <button class="filter-btn" data-filter="Web App">Web App</button>
  <button class="filter-btn" data-filter="Chatbot">Chatbot</button>
  <button class="filter-btn" data-filter="Aplicativo">Aplicativo</button>
</div>

<div class="projects-grid" id="projectsGrid">
  <!-- projetos com data-category -->
</div>
```

```javascript
document.querySelectorAll('.filter-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    const filter = btn.dataset.filter;
    document.querySelectorAll('.project-card').forEach(card => {
      card.style.display = 
        filter === 'all' || card.dataset.category === filter ? 'flex' : 'none';
    });
  });
});
```

---

## 3. **Animação ao Scroll (Fade-In)**
Cards e elementos aparecem com animação conforme o usuário rola.

```css
.fade-in {
  opacity: 0;
  transform: translateY(30px);
  animation: fadeInUp 0.6s ease-out forwards;
}

@keyframes fadeInUp {
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
```

```javascript
const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.classList.add('fade-in');
      observer.unobserve(entry.target);
    }
  });
});

document.querySelectorAll('.project-card, .skill
```

