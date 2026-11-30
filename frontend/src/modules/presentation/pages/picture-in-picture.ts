export function openGuidanceWindows(
  url: string,
  requestWindow: (() => Promise<Window>) | undefined,
  open: (url: string, target: string) => Window | null,
) {
  let pip: Promise<Window> | null = null;
  try {
    pip = requestWindow?.() ?? null;
  } catch {
    // The site can still open when the browser rejects picture-in-picture.
  }
  const destination = open(url, "_blank");
  if (destination) destination.opener = null;
  return { pip, blocked: !destination };
}
