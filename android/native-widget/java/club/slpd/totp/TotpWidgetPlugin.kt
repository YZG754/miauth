package club.slpd.totp

import android.content.Context
import com.getcapacitor.Plugin
import com.getcapacitor.PluginCall
import com.getcapacitor.PluginMethod
import com.getcapacitor.annotation.CapacitorPlugin

/** Bridge: web app calls TotpWidget.setAccounts({json}) after every save,
 *  so the home-screen widget can show current codes. */
@CapacitorPlugin(name = "TotpWidget")
class TotpWidgetPlugin : Plugin() {
    @PluginMethod
    fun setAccounts(call: PluginCall) {
        val json = call.getString("json") ?: "[]"
        context.getSharedPreferences(TotpWidgetProvider.PREFS, Context.MODE_PRIVATE)
            .edit().putString(TotpWidgetProvider.KEY_ACCOUNTS, json).apply()
        TotpWidgetProvider.refreshAll(context)
        call.resolve()
    }
}
