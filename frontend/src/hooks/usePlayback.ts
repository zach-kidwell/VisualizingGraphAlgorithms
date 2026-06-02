import { useEffect, useMemo, useState } from "react";

export function usePlayback(stepCount: number) {
  const [index, setIndex] = useState(0);
  const [playing, setPlaying] = useState(false);
  const [speed, setSpeed] = useState(550);

  useEffect(() => {
    setIndex(0);
    setPlaying(false);
  }, [stepCount]);

  useEffect(() => {
    if (!playing || stepCount === 0) return;
    const id = window.setInterval(() => {
      setIndex((current) => {
        if (current >= stepCount - 1) {
          setPlaying(false);
          return current;
        }
        return current + 1;
      });
    }, speed);
    return () => window.clearInterval(id);
  }, [playing, speed, stepCount]);

  return useMemo(
    () => ({
      index,
      playing,
      speed,
      setSpeed,
      play: () => setPlaying(true),
      pause: () => setPlaying(false),
      reset: () => {
        setPlaying(false);
        setIndex(0);
      },
      next: () => setIndex((current) => Math.min(stepCount - 1, current + 1)),
      previous: () => setIndex((current) => Math.max(0, current - 1)),
      setIndex,
    }),
    [index, playing, speed, stepCount]
  );
}
