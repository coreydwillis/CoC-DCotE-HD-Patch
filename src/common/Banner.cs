using System;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.IO;
using System.Windows.Forms;

namespace CoCHD
{
    /// <summary>The header of the launcher and the setup: a dark hero image with the game's name. The photo is one
    /// of the main menu's screens, taken from the installed game at run time and never shipped.</summary>
    static class Banner
    {
        /// <summary>One of the main menu's "engaging screens" (from the installed game), toned down; null if none.</summary>
        public static Bitmap Load(string dir)
        {
            try
            {
                if (string.IsNullOrEmpty(dir))
                    return null;
                var screens = Directory.GetFiles(Path.Combine(dir, @"MainMenu\ENGAGINGSCREENS"), "*.dds");
                if (screens.Length == 0)
                    return null;
                Array.Sort(screens, StringComparer.OrdinalIgnoreCase);
                var bmp = Dds.Load(screens[new Random().Next(screens.Length)]);
                if (bmp != null)
                    Dds.Tone(bmp);
                return bmp;
            }
            catch (Exception)
            {
                return null;
            }
        }

        /// <summary>The hero: always dark, so its text is white in light and dark mode alike.</summary>
        public static void Paint(Graphics g, Rectangle r, Color behind, Bitmap photo, string subtitle)
        {
            g.Clear(behind);
            g.SmoothingMode = SmoothingMode.AntiAlias;
            g.InterpolationMode = InterpolationMode.HighQualityBicubic;
            g.PixelOffsetMode = PixelOffsetMode.HighQuality;
            using (var clip = Theme.Round(new RectangleF(r.X, r.Y, r.Width, r.Height), Theme.OverlayRadius))
            {
                var state = g.Save();
                g.SetClip(clip);
                var deep = Theme.HighContrast ? Color.Black : Theme.Blend(Theme.Accent, Color.Black, 0.22);
                using (var b = new LinearGradientBrush(r, deep, Theme.Hex(0x101010), LinearGradientMode.Horizontal))
                    g.FillRectangle(b, r);
                if (photo != null && !Theme.HighContrast)
                {
                    // the photograph fills the right part; its left side is transparent (Dds.Tone), so it fades in
                    int w = Math.Min(r.Width, r.Height * 3);
                    var dst = new Rectangle(r.Right - w, r.Top, w, r.Height);
                    float srcH = photo.Width * r.Height / (float)w;
                    g.DrawImage(photo, dst, new RectangleF(0, (photo.Height - srcH) / 2f, photo.Width, srcH), GraphicsUnit.Pixel);
                }
                g.Restore(state);
                if (Theme.HighContrast)
                    using (var p = new Pen(Theme.Text))
                        g.DrawPath(p, clip);
            }

            int x = r.X + Theme.S(24);
            var flags = TextFormatFlags.NoPrefix | TextFormatFlags.SingleLine | TextFormatFlags.EndEllipsis;
            int capH = TextRenderer.MeasureText("Ag", Theme.Caption).Height;
            int titleH = TextRenderer.MeasureText("Ag", Theme.Title).Height;
            int subH = TextRenderer.MeasureText("Ag", Theme.Body).Height;
            int y = r.Y + (r.Height - capH - titleH - subH + Theme.S(4)) / 2;
            var white = Theme.HighContrast ? Theme.Text : Color.White;
            var soft = Theme.HighContrast ? Theme.Text : Color.FromArgb(214, 214, 214);
            TextRenderer.DrawText(g, "CALL OF CTHULHU", Theme.Caption, new Rectangle(x, y, r.Width - x, capH), soft, flags);
            y += capH - Theme.S(2);
            TextRenderer.DrawText(g, "Dark Corners of the Earth", Theme.Title, new Rectangle(x - Theme.S(1), y, r.Width - x, titleH), white, flags);
            y += titleH + Theme.S(2);
            TextRenderer.DrawText(g, subtitle, Theme.Body, new Rectangle(x, y, r.Width - x, subH), soft, flags);
        }
    }
}
