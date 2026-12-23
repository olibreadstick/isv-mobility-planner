// Configure the settings endpoint in frontend/.env.
const SETTINGS_WEBHOOK_URL = import.meta.env.VITE_SETTINGS_WEBHOOK_URL || "";
export const USER_SETTINGS_ID = "prototype_user_1";

async function requestSettings(payload) {
  if (!SETTINGS_WEBHOOK_URL) throw new Error("Set VITE_SETTINGS_WEBHOOK_URL in frontend/.env");
  const response = await fetch(SETTINGS_WEBHOOK_URL, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  if (!response.ok) throw new Error(`Settings request failed (HTTP ${response.status})`);
  const text = await response.text();
  if (!text.trim() && payload.action === "save_settings") return {};
  const data = JSON.parse(text);
  const record = Array.isArray(data) ? data[0] : data;
  if (!record || record.error || record.success === false) throw new Error("Settings request failed");
  return record;
}

export async function getSettings(userId = USER_SETTINGS_ID) {
  const data = await requestSettings({ action: "get_settings", user_id: userId });
  if (!data.settings) throw new Error("Missing settings in response");
  return data;
}

export function saveSettings(settings, userId = USER_SETTINGS_ID) {
  return requestSettings({ action: "save_settings", user_id: userId, settings });
}
