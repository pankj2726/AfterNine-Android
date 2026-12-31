package studio.afternine.player;
import android.app.Activity;
import android.os.Bundle;
import android.webkit.*;
import android.view.*;
import android.content.Intent;
import android.widget.FrameLayout;
import android.widget.Toast;
import java.io.ByteArrayInputStream;
import java.nio.charset.StandardCharsets;
public final class Main extends Activity {
    private WebView player;
    private View full;
    private WebChromeClient.CustomViewCallback callback;
    private void leaveFull(){
        if(full==null)return;
        ((ViewGroup) full.getParent()).removeView(full);
        full=null;
        callback.onCustomViewHidden();
        callback=null;
    }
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
        player.setWebChromeClient(new WebChromeClient(){
            @Override public void onShowCustomView(View view,CustomViewCallback cb){
                if(full!=null){cb.onCustomViewHidden();return;}
                full=view;callback=cb;
                addContentView(view,new FrameLayout.LayoutParams(-1,-1));
            }
            @Override public void onHideCustomView(){leaveFull();}
        });
        player.setWebViewClient(new WebViewClient(){
            @Override public boolean shouldOverrideUrlLoading(WebView view,WebResourceRequest req){
                android.net.Uri uri=req.getUrl();
                if(!req.isForMainFrame())return !"https".equals(uri.getScheme()) && !"about".equals(uri.getScheme());
                if(req.hasGesture() && "https".equals(uri.getScheme()) && uri.getHost()!=null){
                    try { startActivity(new Intent(Intent.ACTION_VIEW,uri).addCategory(Intent.CATEGORY_BROWSABLE)); }
                    catch(android.content.ActivityNotFoundException e){Toast.makeText(Main.this,"No browser available",Toast.LENGTH_SHORT).show();}
                }
                return true;
            }
            @Override public WebResourceResponse shouldInterceptRequest(WebView view,WebResourceRequest req){
                android.net.Uri u=req.getUrl();
                if("studio.afternine.player".equals(u.getHost()) && u.getPath()!=null && u.getPath().matches("/[A-Za-z0-9_-]{11}")){
                    String html="<style>*{margin:0;width:100%;height:100%;border:0}</style><iframe allowfullscreen src='https://www.youtube.com/embed"+u.getPath()+"'></iframe>";
                    return new WebResourceResponse("text/html","UTF-8",new ByteArrayInputStream(html.getBytes(StandardCharsets.UTF_8)));
                }
                return null;
            }
        });
        player.loadUrl("file:///android_asset/index.html");
    }
    @Override public void onBackPressed(){
        if(full!=null){leaveFull();return;}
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
