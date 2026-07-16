//! Rust — Tropics theme preview

use std::collections::HashMap;
use std::fmt::{self, Display, Formatter};

/// A tropical color palette extracted from scenery.
#[derive(Debug, Clone, PartialEq)]
pub struct Palette {
    pub sky: &'static str,
    pub palm: &'static str,
    pub sunset: &'static str,
}

impl Default for Palette {
    fn default() -> Self {
        Self {
            sky: "#3BA4C4",
            palm: "#2D6A4F",
            sunset: "#FF8C61",
        }
    }
}

impl Display for Palette {
    fn fmt(&self, f: &mut Formatter<'_>) -> fmt::Result {
        write!(f, "sky={}, palm={}, sunset={}", self.sky, self.palm, self.sunset)
    }
}

/// Theme variant selector.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Variant {
    Light,
    Dark,
}

impl Variant {
    pub fn as_str(self) -> &'static str {
        match self {
            Self::Light => "tropics-light",
            Self::Dark => "tropics-dark",
        }
    }
}

pub struct ThemeManager<'a> {
    variant: Variant,
    palette: &'a Palette,
    cache: HashMap<String, String>,
}

impl<'a> ThemeManager<'a> {
    pub fn new(palette: &'a Palette) -> Self {
        Self {
            variant: Variant::Light,
            palette,
            cache: HashMap::new(),
        }
    }

    pub fn switch(&mut self, variant: Variant) {
        self.variant = variant;
        self.cache.clear();
    }

    pub fn resolve(&mut self, key: &str) -> Option<&String> {
        if !self.cache.contains_key(key) {
            let value = match key {
                "sky" => self.palette.sky.to_string(),
                "palm" => self.palette.palm.to_string(),
                "sunset" => self.palette.sunset.to_string(),
                _ => return None,
            };
            self.cache.insert(key.to_string(), value);
        }
        self.cache.get(key)
    }

    pub fn variant(&self) -> Variant {
        self.variant
    }
}

// Macros, lifetimes, traits, and pattern matching
macro_rules! tropical {
    ($name:ident = $color:expr) => {
        const $name: &str = $color;
    };
}

tropical!(SKY_CYAN = "#3BA4C4");
tropical!(PALM_GREEN = "#2D6A4F");

fn main() {
    let palette = Palette::default();
    let mut manager = ThemeManager::new(&palette);

    manager.switch(Variant::Dark);

    if let Some(color) = manager.resolve("sunset") {
        println!("Sunset color: {color}");
    }

    match manager.variant() {
        Variant::Light => println!("Bright tropical day"),
        Variant::Dark => println!("Moody tropical dusk"),
    }
}
