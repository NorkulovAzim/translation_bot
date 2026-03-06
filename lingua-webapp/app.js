const webApp = Telegram.WebApp;
webApp.ready();
webApp.expand();

// Apply Telegram theme colors
const theme = webApp.themeParams;
document.body.style.setProperty(
  "--tg-theme-bg-color",
  theme.bg_color || "#ffffff"
);
document.body.style.setProperty(
  "--tg-theme-text-color",
  theme.text_color || "#000000"
);
document.body.style.setProperty(
  "--tg-theme-hint-color",
  theme.hint_color || "#888888"
);
document.body.style.setProperty(
  "--tg-theme-button-color",
  theme.button_color || "#3390ec"
);
document.body.style.setProperty(
  "--tg-theme-button-text-color",
  theme.button_text_color || "#ffffff"
);
document.body.style.setProperty(
  "--tg-theme-secondary-bg-color",
  theme.secondary_bg_color || "#f0f0f0"
);

// Personal greeting
const user = webApp.initDataUnsafe.user;
if (user && user.first_name) {
  document.getElementById(
    "greeting"
  ).innerHTML = `Salom, ${user.first_name}! 👋`;
}

// Menu click handler
window.handleMenu = function (action) {
  webApp.sendData(JSON.stringify({ action: action }));
  webApp.showAlert(`Siz tanladingiz: ${action}`);
};

// Phone number button
document.getElementById("send-number").addEventListener("click", () => {
  webApp.requestContact().then((result) => {
    if (result && result.status === "sent") {
      const phone = result.phone_number;
      webApp.showAlert(`Rahmat! Raqamingiz ${phone} saqlandi.`);
      // TODO: later send to your backend
    }
  });
});

// Back button
document.getElementById("back").addEventListener("click", () => {
  webApp.close();
});
