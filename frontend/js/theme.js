// Toggle and persist the preferred visual theme.
export function toggleTheme() {
  const nextTheme = document.documentElement.dataset.theme === 'dark'
    ? 'light'
    : 'dark';

  document.documentElement.dataset.theme = nextTheme;
  localStorage.theme = nextTheme;
}
