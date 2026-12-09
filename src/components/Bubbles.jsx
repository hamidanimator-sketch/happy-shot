import { useMemo } from "react";

/**
 * Subconscious carbonation: slow bubbles drifting up the viewport.
 * Purely decorative, disabled for reduced-motion users via CSS.
 */
export default function Bubbles({ count = 14 }) {
  const bubbles = useMemo(
    () =>
      Array.from({ length: count }, (_, index) => {
        const size = 3 + Math.random() * 9;
        return {
          id: index,
          left: Math.random() * 100,
          size,
          duration: 16 + Math.random() * 16,
          delay: Math.random() * 18,
          opacity: 0.25 + Math.random() * 0.4,
        };
      }),
    [count]
  );

  return (
    <div className="bubbles" aria-hidden="true">
      {bubbles.map((bubble, index) => (
        <span
          key={index}
          className="bubble"
          style={{
            left: `${bubbles[index].left}%`,
            width: bubbles[index].size,
            height: bubbles[index].size,
            animationDuration: `${18 + bubbles[index].size * 1.6}s`,
            animationDelay: `${index * 1.7}s`,
          }}
        />
      ))}
    </div>
  );
}
