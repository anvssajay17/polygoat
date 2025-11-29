// Theme colors based on the background image
export const theme = {
  colors: {
    // Primary blues from the image
    deepBlue: '#1a3a5f',
    etherealBlue: '#4a90e2',
    lightBlue: '#7bb3f0',
    glowBlue: '#a8d5f5',
    
    // Accent colors
    goldenWhite: '#fff9e6',
    softOrange: '#ffb366',
    warmOrange: '#ff8c42',
    purple: '#9b7bb8',
    
    // Text colors
    textPrimary: 'rgba(255, 255, 255, 0.95)',
    textSecondary: 'rgba(255, 255, 255, 0.85)',
    textTertiary: 'rgba(255, 255, 255, 0.7)',
    
    // Glassmorphism
    glassBg: 'rgba(255, 255, 255, 0.15)',
    glassBorder: 'rgba(255, 255, 255, 0.2)',
    glassHover: 'rgba(255, 255, 255, 0.25)',
    
    // Error (subtle red with theme)
    errorBg: 'rgba(255, 140, 66, 0.2)',
    errorText: 'rgba(255, 200, 150, 0.95)',
    
    // Success
    successBg: 'rgba(123, 179, 240, 0.2)',
    successText: 'rgba(200, 230, 255, 0.95)',
  },
  
  gradients: {
    background: 'linear-gradient(135deg, #1a3a5f 0%, #4a90e2 50%, #9b7bb8 100%)',
    glow: 'radial-gradient(circle, rgba(255, 249, 230, 0.3) 0%, transparent 70%)',
  },
  
  shadows: {
    text: '0 2px 12px rgba(0, 0, 0, 0.4), 0 0 20px rgba(123, 179, 240, 0.3)',
    textStrong: '0 2px 16px rgba(0, 0, 0, 0.5), 0 0 30px rgba(255, 249, 230, 0.4)',
    glass: '0 8px 32px 0 rgba(31, 38, 135, 0.37)',
  }
}

