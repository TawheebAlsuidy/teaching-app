package com.thaker.app;

import android.animation.ValueAnimator;
import android.content.Context;
import android.graphics.Canvas;
import android.graphics.LinearGradient;
import android.graphics.Paint;
import android.graphics.RectF;
import android.graphics.Shader;
import android.util.AttributeSet;
import android.view.View;
import android.view.animation.DecelerateInterpolator;

public class RingProgressView extends View {
    private float targetPct = 0f;
    private float curPct = 0f;
    private final Paint trackPaint = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Paint arcPaint = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final RectF oval = new RectF();
    private LinearGradient grad;

    public RingProgressView(Context c) { super(c); init(c); }
    public RingProgressView(Context c, AttributeSet a) { super(c, a); init(c); }
    public RingProgressView(Context c, AttributeSet a, int d) { super(c, a, d); init(c); }

    private void init(Context c) {
        float sw = 12f * getResources().getDisplayMetrics().density;
        trackPaint.setStyle(Paint.Style.STROKE);
        trackPaint.setStrokeWidth(sw);
        trackPaint.setColor(ThemeUtil.resolveColor(c, R.attr.thakerRingTrack, 0xFFE2EFE9));

        arcPaint.setStyle(Paint.Style.STROKE);
        arcPaint.setStrokeWidth(sw);
        arcPaint.setStrokeCap(Paint.Cap.ROUND);
        arcPaint.setColor(0xFF059669);
    }

    public void setProgress(int pct) {
        targetPct = Math.max(0f, Math.min(100f, pct));
        ValueAnimator anim = ValueAnimator.ofFloat(0f, targetPct);
        anim.setDuration(850);
        anim.setInterpolator(new DecelerateInterpolator());
        anim.addUpdateListener(a -> {
            curPct = (float) a.getAnimatedValue();
            invalidate();
        });
        anim.start();
    }

    @Override
    protected void onSizeChanged(int w, int h, int oldw, int oldh) {
        super.onSizeChanged(w, h, oldw, oldh);
        if (w > 0 && h > 0) {
            grad = new LinearGradient(0, 0, w, h, 0xFF34D399, 0xFF059669, Shader.TileMode.CLAMP);
            arcPaint.setShader(grad);
        }
    }

    @Override
    protected void onDraw(Canvas canvas) {
        super.onDraw(canvas);
        float pad = trackPaint.getStrokeWidth() * 0.75f;
        oval.set(pad, pad, getWidth() - pad, getHeight() - pad);
        canvas.drawOval(oval, trackPaint);
        float sweep = (curPct / 100f) * 360f;
        if (sweep > 0.5f) {
            canvas.drawArc(oval, -90f, sweep, false, arcPaint);
        }
    }
}
