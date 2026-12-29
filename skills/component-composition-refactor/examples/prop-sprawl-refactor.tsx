// BEFORE: 5 booleans allow 32 combinations (most invalid)
type BadBannerProps = {
  title: string;
  isError?: boolean;
  isWarning?: boolean;
  showRetry?: boolean;
  showDismiss?: boolean;
  onRetry?: () => void;
  onDismiss?: () => void;
};

// AFTER: Explicit variant + composable actions slot
import type { ReactNode } from 'react';

type BannerVariant = 'info' | 'warning' | 'error';

export function Banner({
  variant = 'info',
  title,
  actions,
  children,
}: {
  variant?: BannerVariant;
  title: string;
  actions?: ReactNode;
  children?: ReactNode;
}) {
  return (
    <div role="status" data-variant={variant}>
      <strong>{title}</strong>
      {children}
      {actions && <div>{actions}</div>}
    </div>
  );
}
