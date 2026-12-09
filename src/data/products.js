export const PRODUCTS = [
  {
    slug: "apple",
    name: "Orchard Apple",
    category: "Fruit Ferment",
    tint: "#E9EFD9",
    image: "/media/apple.webp",
    tagline: "Crisp orchard apple",
    description:
      "Pressed orchard apples, slowly fermented for a bright, orchard-fresh sparkle with a dry, elegant close.",
    notes: ["Crisp", "Orchard fruit", "Dry"],
  },
  {
    slug: "grape",
    name: "Wild Grape",
    category: "Fruit Ferment",
    tint: "#E6DDEE",
    image: "/media/grape.webp",
    tagline: "Dark vine, soft finish",
    description:
      "Whole dark grapes bring a rounded, wine-adjacent depth that stays refreshing and never sweet.",
    notes: ["Rounded", "Vine", "Dry"],
  },
  {
    slug: "barberry",
    name: "Barberry Blush",
    category: "Wild Berry Ferment",
    tint: "#F4DFDC",
    image: "/media/apple.webp",
    tagline: "Bright, tart berry",
    description:
      "Sun-dried barberries lend a vivid tartness and a warm blush to this crisp, gently spiced pour.",
    notes: ["Tart", "Berry", "Bright"],
  },
  {
    slug: "date",
    name: "Date & Amber",
    category: "Orchard Ferment",
    tint: "#F2E4D2",
    image: "/media/date.webp",
    tagline: "Amber, soft spice",
    description:
      "Slow-ripened dates bring a mellow caramel depth and a silky, rounded body to the pour.",
    notes: ["Amber", "Silky", "Warm"],
  },
  {
    slug: "lemon-ginger",
    name: "Lemon & Ginger",
    category: "Botanical Ferment",
    tint: "#F6F0D6",
    image: "/media/lemon-ginger.webp",
    tagline: "Citrus with a warm lift",
    description:
      "Hand-peeled lemon and fresh ginger root give a bright citrus snap with a gentle, lingering warmth.",
    notes: ["Citrus", "Ginger", "Bright"],
  },
  {
    slug: "mint",
    name: "Garden Mint",
    category: "Botanical Ferment",
    tint: "#E4EFE3",
    image: "/media/hero-bottle.webp",
    tagline: "Cool, clean, green",
    description:
      "Fresh garden mint steeped cold, for a clean, cooling sparkle that finishes crisp.",
    notes: ["Cooling", "Herbal", "Crisp"],
  },
  {
    slug: "rosemary",
    name: "Wild Rosemary",
    category: "Botanical Ferment",
    tint: "#E7EDE0",
    image: "/media/rosemary.webp",
    tagline: "Pine, resin, sunlight",
    description:
      "Aromatic rosemary gives a savoury, sunlit edge — botanical, dry and quietly complex.",
    notes: ["Herbal", "Resinous", "Dry"],
  },
  {
    slug: "tarragon",
    name: "Tarragon Leaf",
    category: "Botanical Ferment",
    tint: "#E9EBDC",
    image: "/media/tarragon.webp",
    tagline: "Aniseed, green, bright",
    description:
      "Fresh tarragon carries a delicate anise note through a crisp, fine-beaded sparkle.",
    notes: ["Anise", "Leafy", "Crisp"],
  },
  {
    slug: "coffee",
    name: "Roasted Coffee",
    category: "Roasted Ferment",
    tint: "#EADFD3",
    image: "/media/coffee.webp",
    tagline: "Roast, cocoa, depth",
    description:
      "Cold-steeped roasted coffee meets natural carbonation for a dark, cocoa-rich and surprisingly light pour.",
    notes: ["Roast", "Cocoa", "Deep"],
  },
];

export const getProduct = (slug) => PRODUCTS.find((product) => product.slug === slug);
