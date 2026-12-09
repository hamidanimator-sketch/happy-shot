import React from "react";

function Svg({ size = 18, children, fill = "none", sw = 1.5 }) {
  return (
    <svg
      width={size}
      height={size}
      viewBox="0 0 24 24"
      fill={fill}
      stroke={fill === "none" ? "currentColor" : "none"}
      strokeWidth={sw}
      strokeLinecap="round"
      strokeLinejoin="round"
      aria-hidden="true"
      focusable="false"
    >
      {children}
    </svg>
  );
}

export const Menu = ({ size }) => (
  <Svg size={size}>
    <path d="M4 7h16M4 12h16M4 17h16" />
  </Svg>
);

export const X = ({ size }) => (
  <Svg size={size}>
    <path d="M6 6l12 12M18 6L6 18" />
  </Svg>
);

export const ArrowRight = ({ size = 16 }) => (
  <Svg size={size}>
    <path d="M4 12h15" />
    <path d="m13 6 6 6-6 6" />
  </Svg>
);

export const ArrowLeft = ({ size = 16 }) => (
  <Svg size={size}>
    <path d="M20 12H5" />
    <path d="m11 6-6 6 6 6" />
  </Svg>
);

export const ArrowDown = ({ size }) => (
  <Svg size={size}>
    <path d="M12 4v15" />
    <path d="m6 13 6 6 6-6" />
  </Svg>
);

export const Check = ({ size }) => (
  <Svg size={size} sw={1.8}>
    <path d="m5 13 4 4L19 7" />
  </Svg>
);

export const Leaf = ({ size }) => (
  <Svg size={size}>
    <path d="M20 4c-8 0-14 4-14 11a5 5 0 0 0 5 5c7 0 9-6 9-16Z" />
    <path d="M11 17c0-4 2-7 5-9" />
  </Svg>
);

export const Sprout = ({ size }) => (
  <Svg size={size}>
    <path d="M12 20V9" />
    <path d="M12 12c0-5-3.5-7-8-7 0 5 3 7.5 8 7Z" />
    <path d="M12 12c0-4 2.5-6 6.5-6.5C18.5 9 16 11.5 12 12Z" />
  </Svg>
);

export const ShieldCheck = ({ size }) => (
  <Svg size={size}>
    <path d="M12 3l7 3v6c0 4.2-2.8 7-7 9-4.2-2-7-4.8-7-9V6l7-3Z" />
    <path d="m9 12 2 2 4-4" />
  </Svg>
);

export const Sparkles = ({ size }) => (
  <Svg size={size}>
    <path d="M12 3.5c.9 3.4 2.1 4.6 5.5 5.5-3.4.9-4.6 2.1-5.5 5.5-.9-3.4-2.1-4.6-5.5-5.5 3.4-.9 4.6-2.1 5.5-5.5Z" />
    <path d="M17.5 15c.5 1.8 1.1 2.5 3 3-1.9.5-2.6 1.1-3 3-.5-1.9-1.2-2.6-3-3 1.8-.4 2.5-1.6 3-3Z" />
  </Svg>
);

export const Globe = ({ size }) => (
  <Svg size={size}>
    <circle cx="12" cy="12" r="9" />
    <path d="M3 12h18" />
    <path d="M12 3c2.5 2.6 3.8 5.7 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.7-3.8-9S9.5 5.6 12 3Z" />
  </Svg>
);

export const Mail = ({ size }) => (
  <Svg size={size}>
    <rect x="3" y="5.5" width="18" height="13" rx="2.5" />
    <path d="m4.5 7.5 7.5 5.5 7.5-5.5" />
  </Svg>
);

export const Phone = ({ size }) => (
  <Svg size={size}>
    <path d="M6.5 4h3l1.5 4-2 1.3a11 11 0 0 0 5.2 5.2L15.5 12l4 1.5v3a2 2 0 0 1-2.2 2A15 15 0 0 1 4.5 6.2 2 2 0 0 1 6.5 4Z" />
  </Svg>
);

export const MapPin = ({ size }) => (
  <Svg size={size}>
    <path d="M12 21s7-6.2 7-11a7 7 0 1 0-14 0c0 4.8 7 11 7 11Z" />
    <circle cx="12" cy="10" r="2.4" />
  </Svg>
);

export const Instagram = ({ size }) => (
  <Svg size={size}>
    <rect x="4" y="4" width="16" height="16" rx="5" />
    <circle cx="12" cy="12" r="3.6" />
    <circle cx="17" cy="7" r="0.9" fill="currentColor" stroke="none" />
  </Svg>
);

export const Linkedin = ({ size }) => (
  <Svg size={size}>
    <path d="M5 9h3v11H5zM6.5 5.5a1.6 1.6 0 1 1 0 3.2 1.6 1.6 0 0 1 0-3.2Z" />
    <path d="M11 20v-6.2c0-1.6.8-2.6 2.2-2.6 1.4 0 2 .9 2 2.4V20" />
    <path d="M15.2 12.6c.5-1 1.4-1.6 2.6-1.6 2 0 2.8 1.3 2.8 3.6V20" />
  </Svg>
);

export const Star = ({ size }) => (
  <Svg size={size} fill="currentColor">
    <path d="m12 3.5 2.6 5.4 5.9.8-4.3 4.2 1 5.9L12 17.5l-5.2 2.8 1-5.9L3.5 10.2l5.9-.8L12 3.5Z" />
  </Svg>
);
