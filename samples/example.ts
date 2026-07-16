// TypeScript — Tropics theme preview
import { readFile } from 'node:fs/promises';

/** Fetches and parses a tropical config file. */
export async function loadConfig(path: string): Promise<Config> {
  const raw = await readFile(path, 'utf-8');
  return JSON.parse(raw) as Config;
}

export interface Config {
  readonly theme: 'light' | 'dark';
  palette: ColorPalette;
}

export type ColorPalette = {
  sky: string;
  palm: string;
  sunset: string;
};

export enum Variant {
  Light = 'tropics-light',
  Dark = 'tropics-dark',
}

export class ThemeManager {
  private active: Variant = Variant.Light;

  constructor(private config: Config) {}

  @deprecated('Use switchVariant instead')
  toggle(): void {
    this.active =
      this.active === Variant.Light ? Variant.Dark : Variant.Light;
  }

  switchVariant(variant: Variant): void {
    this.active = variant;
    console.log(`Switched to ${variant}`);
  }

  get colors(): ColorPalette {
    return this.config.palette;
  }
}

// Generics, union types, optional chaining
export function mergePalettes<T extends ColorPalette>(
  base: T,
  overrides: Partial<T>,
): T {
  return { ...base, ...overrides };
}

const DEFAULT: Config = {
  theme: 'light',
  palette: { sky: '#3BA4C4', palm: '#2D6A4F', sunset: '#FF8C61' },
};

const manager = new ThemeManager(DEFAULT);
manager.switchVariant(Variant.Dark);

// JSX-style (if using TSX extension)
// const App = () => <div className="tropical">Hello</div>;
