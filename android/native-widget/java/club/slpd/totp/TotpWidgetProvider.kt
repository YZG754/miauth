package club.slpd.totp

import android.app.PendingIntent
import android.appwidget.AppWidgetManager
import android.appwidget.AppWidgetProvider
import android.content.ClipData
import android.content.ClipboardManager
import android.content.ComponentName
import android.content.Context
import android.content.Intent
import android.widget.RemoteViews
import android.widget.Toast
import org.json.JSONArray
import java.nio.ByteBuffer
import javax.crypto.Mac
import javax.crypto.spec.SecretKeySpec

/** Home-screen widget: shows first accounts' codes, refreshes every minute
 *  (updatePeriodMillis) and on tap; tapping a row copies that code.
 *  Accounts are synced from the web app via TotpWidgetPlugin into
 *  SharedPreferences "totp_widget" (same device only, unencrypted like the app). */
class TotpWidgetProvider : AppWidgetProvider() {
    override fun onUpdate(ctx: Context, mgr: AppWidgetManager, ids: IntArray) {
        for (id in ids) updateWidget(ctx, mgr, id)
    }

    override fun onReceive(ctx: Context, intent: Intent) {
        super.onReceive(ctx, intent)
        when (intent.action) {
            ACTION_COPY -> {
                val code = intent.getStringExtra(EXTRA_CODE) ?: return
                val cm = ctx.getSystemService(Context.CLIPBOARD_SERVICE) as ClipboardManager
                cm.setPrimaryClip(ClipData.newPlainText("TOTP", code))
                Toast.makeText(ctx, code, Toast.LENGTH_SHORT).show()
                refreshAll(ctx)
            }
            ACTION_REFRESH -> refreshAll(ctx)
        }
    }

    companion object {
        const val ACTION_COPY = "club.slpd.totp.WIDGET_COPY"
        const val ACTION_REFRESH = "club.slpd.totp.WIDGET_REFRESH"
        const val EXTRA_CODE = "code"
        const val PREFS = "totp_widget"
        const val KEY_ACCOUNTS = "accounts_json"
        private val ROWS = intArrayOf(R.id.row1, R.id.row2, R.id.row3, R.id.row4)

        fun refreshAll(ctx: Context) {
            val mgr = AppWidgetManager.getInstance(ctx)
            val ids = mgr.getAppWidgetIds(ComponentName(ctx, TotpWidgetProvider::class.java))
            for (id in ids) updateWidget(ctx, mgr, id)
        }

        fun updateWidget(ctx: Context, mgr: AppWidgetManager, widgetId: Int) {
            val views = RemoteViews(ctx.packageName, R.layout.totp_widget)
            val json = ctx.getSharedPreferences(PREFS, Context.MODE_PRIVATE)
                .getString(KEY_ACCOUNTS, "[]") ?: "[]"
            val accounts = try { JSONArray(json) } catch (e: Exception) { JSONArray() }
            for (i in ROWS.indices) {
                if (i < accounts.length()) {
                    val a = accounts.getJSONObject(i)
                    val code = try {
                        totp(a.getString("secret"), a.optInt("digits", 6), a.optInt("period", 30))
                    } catch (e: Exception) { "------" }
                    val shown = if (code.length == 6) code.substring(0, 3) + " " + code.substring(3) else code
                    views.setTextViewText(ROWS[i],
                        "${a.optString("issuer")} ${a.optString("account")}   $shown")
                    views.setViewVisibility(ROWS[i], android.view.View.VISIBLE)
                    val intent = Intent(ctx, TotpWidgetProvider::class.java).apply {
                        action = ACTION_COPY; putExtra(EXTRA_CODE, code)
                    }
                    views.setOnClickPendingIntent(ROWS[i], PendingIntent.getBroadcast(
                        ctx, widgetId * 10 + i, intent,
                        PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE))
                } else {
                    views.setViewVisibility(ROWS[i], android.view.View.GONE)
                }
            }
            if (accounts.length() == 0) {
                views.setTextViewText(R.id.row1, "TOTP — open app to add accounts")
                views.setViewVisibility(R.id.row1, android.view.View.VISIBLE)
            }
            val refresh = Intent(ctx, TotpWidgetProvider::class.java).apply { action = ACTION_REFRESH }
            views.setOnClickPendingIntent(R.id.widget_title, PendingIntent.getBroadcast(
                ctx, widgetId * 10 + 9, refresh,
                PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE))
            mgr.updateAppWidget(widgetId, views)
        }

        fun totp(secretB32: String, digits: Int, period: Int): String {
            val key = base32Decode(secretB32)
            val counter = System.currentTimeMillis() / 1000 / period
            val msg = ByteBuffer.allocate(8).putLong(counter).array()
            val mac = Mac.getInstance("HmacSHA1")
            mac.init(SecretKeySpec(key, "HmacSHA1"))
            val sig = mac.doFinal(msg)
            val off = sig[19].toInt() and 0x0f
            val code = ((sig[off].toInt() and 0x7f) shl 24 or
                ((sig[off + 1].toInt() and 0xff) shl 16) or
                ((sig[off + 2].toInt() and 0xff) shl 8) or
                (sig[off + 3].toInt() and 0xff)) % Math.pow(10.0, digits.toDouble()).toInt()
            return code.toString().padStart(digits, '0')
        }

        fun base32Decode(s: String): ByteArray {
            val alpha = "ABCDEFGHIJKLMNOPQRSTUVWXYZ234567"
            val clean = s.uppercase().replace(Regex("[\\s=-]"), "")
            val out = mutableListOf<Byte>()
            var bits = 0; var value = 0
            for (c in clean) {
                val i = alpha.indexOf(c); require(i >= 0) { "bad base32" }
                value = (value shl 5) or i; bits += 5
                if (bits >= 8) { out.add(((value shr (bits - 8)) and 0xff).toByte()); bits -= 8 }
            }
            return out.toByteArray()
        }
    }
}
