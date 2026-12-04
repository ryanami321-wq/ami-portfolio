document.addEventListener('DOMContentLoaded', () => {
  const header = document.getElementById('siteHeader');
  const navToggle = document.getElementById('navToggle');
  const navLinks = document.getElementById('navLinks');
  const navItems = document.querySelectorAll('.nav-link');
  const sections = document.querySelectorAll('main section[id]');

  // Header scroll state + active section scroll-spy
  const handleScroll = () => {
    if (header) {
      header.classList.toggle('scrolled', window.scrollY > 12);
    }

    const scrollPos = window.scrollY + 140;
    sections.forEach((section) => {
      const top = section.offsetTop;
      const height = section.offsetHeight;
      const id = section.getAttribute('id');
      if (scrollPos >= top && scrollPos < top + height) {
        navItems.forEach((link) => {
          link.classList.toggle('active', link.getAttribute('href') === `#${id}`);
        });
      }
    });
  };

  window.addEventListener('scroll', handleScroll, { passive: true });
  handleScroll();

  // Mobile menu toggle
  if (navToggle && navLinks) {
    navToggle.addEventListener('click', () => {
      const isOpen = navLinks.classList.toggle('open');
      navToggle.setAttribute('aria-expanded', String(isOpen));
    });

    navItems.forEach((link) => {
      link.addEventListener('click', () => {
        navLinks.classList.remove('open');
        navToggle.setAttribute('aria-expanded', 'false');
      });
    });
  }

  // Scroll reveal animations
  const revealEls = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add('visible');
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.12 }
    );
    revealEls.forEach((el) => observer.observe(el));
  } else {
    revealEls.forEach((el) => el.classList.add('visible'));
  }

  // Project category filtering
  const filterBtns = document.querySelectorAll('.filter-pill');
  const projectCards = document.querySelectorAll('.project-card');

  filterBtns.forEach((btn) => {
    btn.addEventListener('click', () => {
      const filter = btn.dataset.filter;
      filterBtns.forEach((b) => {
        b.classList.remove('active');
        b.setAttribute('aria-selected', 'false');
      });
      btn.classList.add('active');
      btn.setAttribute('aria-selected', 'true');

      projectCards.forEach((card) => {
        const matches = filter === 'all' || card.dataset.category === filter;
        card.classList.toggle('is-hidden', !matches);
      });
    });
  });

  // Project detail modal
  const modal = document.getElementById('projectModal');
  const modalClose = document.getElementById('modalClose');
  const modalTitle = document.getElementById('modalTitle');
  const modalCategory = document.getElementById('modalCategory');
  const modalYear = document.getElementById('modalYear');
  const modalSummary = document.getElementById('modalSummary');
  const modalDetails = document.getElementById('modalDetails');
  const modalStack = document.getElementById('modalStack');

  const closeModal = () => {
    if (modal) modal.hidden = true;
  };

  document.querySelectorAll('.project-link-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      if (!modal) return;
      modalTitle.textContent = btn.dataset.projectTitle || '';
      modalCategory.textContent = btn.dataset.projectCategory || '';
      modalYear.textContent = btn.dataset.projectYear || '';
      modalSummary.textContent = btn.dataset.projectSummary || '';
      modalDetails.textContent = btn.dataset.projectDetails || '';

      modalStack.innerHTML = '';
      (btn.dataset.projectStack || '')
        .split(',')
        .map((item) => item.trim())
        .filter(Boolean)
        .forEach((tech) => {
          const span = document.createElement('span');
          span.className = 'stack-pill';
          span.textContent = tech;
          modalStack.appendChild(span);
        });

      modal.hidden = false;
    });
  });

  if (modalClose) modalClose.addEventListener('click', closeModal);
  if (modal) {
    modal.addEventListener('click', (e) => {
      if (e.target === modal) closeModal();
    });
  }
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') closeModal();
  });

  // Toast helper & Copy-to-clipboard buttons
  const toast = document.getElementById('toast');
  let toastTimer = null;

  const showToast = (text) => {
    if (!toast) return;
    toast.textContent = text;
    toast.hidden = false;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => {
      toast.hidden = true;
    }, 2400);
  };

  document.querySelectorAll('.copy-btn').forEach((btn) => {
    btn.addEventListener('click', async () => {
      const value = btn.dataset.copy;
      if (!value) return;
      try {
        await navigator.clipboard.writeText(value);
        showToast(`Copied: ${value}`);
      } catch {
        showToast(value);
      }
    });
  });

  // Django AJAX Contact Form
  const contactForm = document.getElementById('contactForm');
  const formFeedback = document.getElementById('formFeedback');
  const submitBtn = document.getElementById('submitBtn');

  if (contactForm) {
    contactForm.addEventListener('submit', async (e) => {
      e.preventDefault();

      // Clear previous errors
      contactForm.querySelectorAll('.field-error').forEach((el) => {
        el.textContent = '';
      });
      if (formFeedback) {
        formFeedback.hidden = true;
        formFeedback.className = 'form-alert';
      }

      const btnLabel = submitBtn?.querySelector('.btn-label');
      if (submitBtn) submitBtn.disabled = true;
      if (btnLabel) btnLabel.textContent = 'Sending...';

      try {
        const response = await fetch(contactForm.action, {
          method: 'POST',
          headers: {
            'X-Requested-With': 'XMLHttpRequest',
          },
          body: new FormData(contactForm),
        });

        const data = await response.json();

        if (response.ok && data.ok) {
          if (formFeedback) {
            formFeedback.textContent = data.message;
            formFeedback.classList.add('form-alert-success');
            formFeedback.hidden = false;
          }
          contactForm.reset();
        } else {
          if (data.errors) {
            Object.entries(data.errors).forEach(([field, msgs]) => {
              const errEl = contactForm.querySelector(`[data-error-for="${field}"]`);
              if (errEl && Array.isArray(msgs) && msgs.length) {
                errEl.textContent = msgs[0];
              }
            });
          }
          if (formFeedback) {
            formFeedback.textContent = data.message || 'Please check your input and try again.';
            formFeedback.classList.add('form-alert-error');
            formFeedback.hidden = false;
          }
        }
      } catch {
        if (formFeedback) {
          formFeedback.textContent = 'Network error. Please try again in a moment.';
          formFeedback.classList.add('form-alert-error');
          formFeedback.hidden = false;
        }
      } finally {
        if (submitBtn) submitBtn.disabled = false;
        if (btnLabel) btnLabel.textContent = 'Send Message';
      }
    });
  }
});
