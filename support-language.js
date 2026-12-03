// Only page navigation: no account, purchase, tracking or stored preference changes.
const languagePicker = document.getElementById("support-language");
if (languagePicker) {
  languagePicker.closest(".language-picker").hidden = false;
  const restoreLanguageSelection = () => {
    const current = Array.from(languagePicker.options).find(
      (option) => option.lang === document.documentElement.lang
    );
    if (current) languagePicker.value = current.value;
  };
  restoreLanguageSelection();
  // Browser history can restore the value chosen just before leaving the old page.
  window.addEventListener("pageshow", restoreLanguageSelection);
  languagePicker.addEventListener("change", () => {
    const destination = new URL(languagePicker.value, window.location.href);
    if (destination.href !== window.location.href) {
      window.location.assign(destination.href);
    }
  });
}
