// Simple logger: prints with time. Console output also appears in the Allure report (stdout).
export function log(message) {
  console.log(`[${new Date().toISOString()}] ${message}`);
}
