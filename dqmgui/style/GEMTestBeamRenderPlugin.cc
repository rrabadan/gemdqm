#include "DQM/DQMRenderPlugin.h"
 
#include "TH1F.h"
#include "TH2F.h"
#include "TCanvas.h"
#include "TPaveStats.h"
#include "TPRegexp.h"
#include "TStyle.h"

#include <cassert>

//----------------------------------------------------------------------------------------------------

class GEMTestBeamRenderPlugin : public DQMRenderPlugin
{

public:
  int nInitColorStatus;
  
  GEMTestBeamRenderPlugin() : DQMRenderPlugin() {
    nInitColorStatus = -1;
  };
  
  virtual bool applies(const VisDQMObject &o, const VisDQMImgInfo &) override
  {
    if ((o.name.find( "GEMTestBeam/" ) != std::string::npos))
      return true;
    return false;
  }

  virtual void preDraw(TCanvas *c, const VisDQMObject &o, const VisDQMImgInfo &, VisDQMRenderInfo &) override
  {
    if (o.object == nullptr)
      return;

    c->cd();

    gStyle->SetOptStat(10);

    if (dynamic_cast<TH1F*>(o.object))
    {
      preDrawTH1F(c, o);
    }
    else if (dynamic_cast<TH2F*>(o.object))
    {
      preDrawTH2F(c, o);
    }
  }

  virtual void postDraw( TCanvas *c, const VisDQMObject &o, const VisDQMImgInfo &imgInfo ) override
  {
    if (o.object == nullptr)
      return;

    c->cd();

    gStyle->SetOptStat(10);

    if (dynamic_cast<TH1F*>(o.object))
    {
      postDrawTH1F(c, o);
    }
    else if (dynamic_cast<TH2F*>(o.object))
    {
      postDrawTH2F(c, o, imgInfo);
    }
  }

private:
  const int kEntriesColor_ = kAzure - 5;
  const int kEfficiencyColor_ = 46;

  void preDrawTH1F(TCanvas *, const VisDQMObject &o)
  {
    if (o.object == nullptr)
      return;

    bool setColor = true;

    TH1F* obj = dynamic_cast<TH1F*>(o.object);
    assert(obj);

    if (setColor)
      obj->SetLineColor(2);

    obj->SetLineWidth(2);
  }

  void preDrawTH2F(TCanvas *, const VisDQMObject &o)
  {
    TH2F* obj = dynamic_cast<TH2F*>(o.object);
    assert(obj);

    obj->SetOption("colz");

    gPad->SetGridx();
    gPad->SetGridy();
  }

  void postDrawTH1F(TCanvas *c, const VisDQMObject &o)
  {
    TH1F* obj = dynamic_cast<TH1F*>(o.object);
    assert(obj);

    c->SetGridx();
    c->SetGridy();
  }

  void postDrawTH2F(TCanvas *c, const VisDQMObject &o, const VisDQMImgInfo &imgInfo)
  {
    TH2F* obj = dynamic_cast<TH2F*>(o.object);
    assert(obj);
      
    float fR = obj->GetYaxis()->GetBinLowEdge(obj->GetNbinsY() + 1) * 1.1;
    float fRatioX = 1.0, fRatioY = 1.0, fRatio;
    if ( imgInfo.width > 0 && imgInfo.height > 0 ) {
      fRatio  = ( (float)imgInfo.width ) / ( (float)imgInfo.height );
      fRatioX = ( fRatio >= 1.0 ? fRatio : 1.0 );
      fRatioY = ( fRatio >= 1.0 ? 1.0    : 1.0 / fRatio );
    }
      
    auto fXL = -fR * fRatioX;
    auto fXH =  fR * fRatioX;
    auto fYL = -fR * fRatioY;
    auto fYH =  fR * fRatioY;
    
    auto hFrame = gPad->DrawFrame(fXL, fYL, fXH, fYH);
    hFrame->SetTitle(obj->GetTitle());

    c->SetGridx();
    c->SetGridy();
  }

  void applyBinNumbering(TH1* obj, const TString&& axis_name) {
    TAxis* axis = nullptr;
    if (axis_name.EqualTo("x"))
      axis = obj->GetXaxis();
    else if (axis_name.EqualTo("y"))
      axis = obj->GetYaxis();
    else
      return;

    if (axis == nullptr) {
      return;
    }

    const int nbins = axis->GetNbins();
    obj->SetNdivisions(-nbins, axis_name);
    for (int bin = 1; bin <= nbins; bin++) {
      const char* label = Form("%d", bin);
      axis->SetBinLabel(bin, label);
    }
  }
};

//----------------------------------------------------------------------------------------------------
static GEMTestBeamRenderPlugin instance;
