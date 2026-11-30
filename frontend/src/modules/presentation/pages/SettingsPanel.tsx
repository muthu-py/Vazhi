import type { Language, Preferences } from "@/modules/interaction";
import type { AssistantCopy } from "../assistant-copy";
import type { ProductCopy } from "../product-copy";

export function SettingsPanel({
  value,
  disabled,
  copy,
  words,
  onChange,
}: {
  value: Preferences;
  disabled: boolean;
  copy: AssistantCopy;
  words: ProductCopy;
  onChange: (value: Preferences) => boolean;
}) {
  const number = new Intl.NumberFormat(value.language);
  const speed = new Intl.NumberFormat(value.language, {
    minimumFractionDigits: 1,
  });
  return (
    <div className="vazhi-options">
      <section className="vazhi-card">
        <label htmlFor="vazhi-language">{copy.language}</label>
        <p id="vazhi-language-hint">{words.languageHint}</p>
        <select
          id="vazhi-language"
          aria-describedby="vazhi-language-hint"
          value={value.language}
          disabled={disabled}
          onChange={(event) =>
            onChange({
              ...value,
              language: event.currentTarget.value as Language,
            })
          }
        >
          <option value="en-IN" lang="en-IN">
            English
          </option>
          <option value="ta-IN" lang="ta-IN">
            தமிழ்
          </option>
          <option value="hi-IN" lang="hi-IN">
            हिन्दी
          </option>
        </select>
      </section>
      <section className="vazhi-card">
        <label htmlFor="vazhi-speed">{copy.speed}</label>
        <p id="vazhi-speed-hint">{words.speedHint}</p>
        <select
          id="vazhi-speed"
          aria-describedby="vazhi-speed-hint"
          value={value.speech_speed}
          disabled={disabled}
          onChange={(event) =>
            onChange({
              ...value,
              speech_speed: Number(event.currentTarget.value),
            })
          }
        >
          {[0.7, 0.8, 0.9, 1, 1.1, 1.2].map((rate) => (
            <option value={rate} key={rate}>
              {speed.format(rate)}×
            </option>
          ))}
        </select>
      </section>
      <section className="vazhi-card">
        <label htmlFor="vazhi-size">{copy.size}</label>
        <p id="vazhi-size-hint">{words.sizeHint}</p>
        <select
          id="vazhi-size"
          aria-describedby="vazhi-size-hint"
          value={value.text_size_px}
          disabled={disabled}
          onChange={(event) =>
            onChange({
              ...value,
              text_size_px: Number(event.currentTarget.value),
            })
          }
        >
          {[22, 26, 30].map((size) => (
            <option value={size} key={size}>
              {number.format(size)}
            </option>
          ))}
        </select>
      </section>
      <section className="vazhi-card">
        <label className="vazhi-check">
          <input
            type="checkbox"
            aria-describedby="vazhi-contrast-hint"
            checked={value.high_contrast}
            disabled={disabled}
            onChange={(event) =>
              onChange({ ...value, high_contrast: event.currentTarget.checked })
            }
          />
          {copy.contrast}
        </label>
        <p id="vazhi-contrast-hint">{words.contrastHint}</p>
      </section>
    </div>
  );
}
