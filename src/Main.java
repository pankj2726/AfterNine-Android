package studio.afternine.player;
import android.app.Activity;
import android.os.Bundle;
import android.webkit.*;
import android.view.*;
public final class Main extends Activity {
    private WebView player;
    @Override public void onCreate(Bundle state){
        super.onCreate(state);
        player=new WebView(this);
        player.setBackgroundColor(0xff101015);
        player.setOnApplyWindowInsetsListener((v,w)->{
            v.setPadding(w.getSystemWindowInsetLeft(),w.getSystemWindowInsetTop(),w.getSystemWindowInsetRight(),w.getSystemWindowInsetBottom());
            return w;
        });
        setContentView(player);
        WebSettings settings=player.getSettings();
        settings.setJavaScriptEnabled(true);
        settings.setDomStorageEnabled(true);
        settings.setAllowFileAccess(false);
        settings.setAllowContentAccess(false);
        settings.setMediaPlaybackRequiresUserGesture(false);
        player.setWebViewClient(new WebViewClient(){
            @Override public boolean shouldOverrideUrlLoading(WebView view,WebResourceRequest req){return true;}
        });
        player.loadUrl("file:///android_asset/index.html");
    }
    @Override public void onBackPressed(){
        player.evaluateJavascript("typeof backHome==='function' && backHome()", result->{
            if(!"true".equals(result)) finish();
        });
    }
    @Override protected void onPause(){
        player.evaluateJavascript("document.querySelector('video')?.pause()",null);
        player.onPause();
        super.onPause();
    }
    @Override protected void onResume(){super.onResume();player.onResume();}
    @Override protected void onDestroy(){player.destroy();super.onDestroy();}
}
