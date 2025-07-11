// frontend/src/components/ui/button.tsx
import { cva, VariantProps } from "class-variance-authority"; // optional utility
import React from "react";

export const buttonStyles = cva(
  "px-4 py-2 rounded-2xl font-medium shadow-sm transition",
  {
    variants: {
      variant: {
        default: "bg-primary text-white hover:opacity-90",
        ghost: "bg-transparent text-primary hover:bg-lightgray",
        destructive: "bg-red-600 text-white hover:bg-red-700",
      },
      size: {
        sm: "text-sm",
        md: "text-base",
      },
    },
    defaultVariants: { variant: "default", size: "md" },
  }
);

export function Button(
  props: React.ButtonHTMLAttributes<HTMLButtonElement> &
    VariantProps<typeof buttonStyles>
) {
  const { variant, size, className, ...rest } = props;
  return <button className={buttonStyles({ variant, size }) + ` ${className||""}`} {...rest}/>;
}
